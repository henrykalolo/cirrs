from .models import NormalizedPlay, UnmatchedClaim, AuditLog
from .wipocos_client import lookup as wipocos_lookup
from django.utils import timezone
from fuzzywuzzy import fuzz


def match_play_to_wipocos(normalized_play, threshold=None, wipocos_lookup_fn=None):
    """Attempt to match a NormalizedPlay to WIPOCOS works.

    Strategy:
    1) If `recording_isrc` present => call WIPOCOS lookup by ISRC
    2) If `composition_iswc` present => call WIPOCOS lookup by ISWC
    3) Else, perform a fuzzy match against titles/artists via a provided lookup function

    `wipocos_lookup_fn` should accept kwargs and return either a dict with `wipocos_work_id` or None.
    `threshold` overrides the source config fuzzy match threshold (default 85).
    """
    # 1) ISRC
    if normalized_play.recording_isrc:
        res = None
        if wipocos_lookup_fn:
            res = wipocos_lookup_fn(isrc=normalized_play.recording_isrc)
        else:
            res = wipocos_lookup(isrc=normalized_play.recording_isrc)
        if res:
            return {'matched': True, 'method': 'isrc', 'wipocos_work_id': res.get('wipocos_work_id'), 'confidence_score': 100}

    # 2) ISWC
    if normalized_play.composition_iswc:
        res = None
        if wipocos_lookup_fn:
            res = wipocos_lookup_fn(iswc=normalized_play.composition_iswc)
        else:
            res = wipocos_lookup(iswc=normalized_play.composition_iswc)
        if res:
            return {'matched': True, 'method': 'iswc', 'wipocos_work_id': res.get('wipocos_work_id'), 'confidence_score': 100}

    # 3) fuzzy match
    effective_threshold = threshold if threshold is not None else (normalized_play.source.config or {}).get('match_threshold', 85)
    candidates = []
    if wipocos_lookup_fn:
        candidates = wipocos_lookup_fn(query=f"{normalized_play.track_title} {normalized_play.artist_name}") or []
    else:
        c = wipocos_lookup(query=f"{normalized_play.track_title} {normalized_play.artist_name}")
        if c:
            candidates = [c]
    best_score = 0
    best = None
    for c in candidates:
        title = c.get('title', '')
        artist = c.get('artist', '')
        score = fuzz.token_set_ratio(f"{normalized_play.track_title} {normalized_play.artist_name}", f"{title} {artist}")
        if score > best_score:
            best_score = score
            best = c
    if best and best_score >= effective_threshold:
        return {'matched': True, 'method': 'fuzzy', 'wipocos_work_id': best.get('wipocos_work_id'), 'confidence_score': best_score}

    # No match => create unmatched claim record
    claim = UnmatchedClaim.objects.create(normalized_play=normalized_play, claim_status='open', claim_ref=f"CLAIM-{normalized_play.id}")
    AuditLog.objects.create(entity_type='unmatched_claim', entity_id=str(claim.id), action='created', payload={'normalized_play_id': str(normalized_play.id)}, performed_by='system')
    return {'matched': False, 'method': None, 'claim_id': str(claim.id), 'confidence_score': 0}
