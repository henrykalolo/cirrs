from celery import shared_task
from .models import IngestionJob, RawUsageFile, RawUsageRow, NormalizedPlay, AuditLog
from django.utils import timezone
from .services import match_play_to_wipocos
from .parsers import get_parser


@shared_task
def process_uploaded_csv(job_id):
    """Celery task: normalize and attempt matching on uploaded CSV rows."""
    try:
        job = IngestionJob.objects.get(id=job_id)
    except IngestionJob.DoesNotExist:
        return {'status': 'job_not_found'}

    job.status = 'processing'
    job.processed_at = timezone.now()
    job.save()

    parser_name = job.ingestion_source.connection.get('parser_name') if job.ingestion_source.connection else None
    parser = get_parser(parser_name)

    raw_files = RawUsageFile.objects.filter(ingestion_job=job)
    for rf in raw_files:
        for row in rf.rows.order_by('row_number').all():
            payload = row.payload
            parsed = parser(payload)
            isrc = parsed.get('isrc')
            iswc = parsed.get('iswc')
            artist = parsed.get('artist')
            title = parsed.get('track')
            plays = int(parsed.get('plays') or 0)
            duration_ms = parsed.get('duration_ms')

            np = NormalizedPlay.objects.create(
                ingestion_job=job,
                raw_row=row,
                source=job.ingestion_source,
                recording_isrc=isrc,
                composition_iswc=iswc,
                artist_name=artist,
                track_title=title,
                duration_ms=duration_ms,
                play_count=plays,
                reporting_period=job.meta.get('reporting_period') if job.meta else None,
                matched=False,
            )

            match = match_play_to_wipocos(np, threshold=(job.ingestion_source.config or {}).get('match_threshold'), wipocos_lookup_fn=None)
            if match.get('matched'):
                np.matched = True
                np.matched_method = match.get('method')
                np.wipocos_work_id = match.get('wipocos_work_id')
                np.confidence_score = match.get('confidence_score')
                np.save()
                AuditLog.objects.create(entity_type='normalized_play', entity_id=str(np.id), action='matched', payload={'method': np.matched_method, 'wipocos_work_id': str(np.wipocos_work_id), 'confidence_score': np.confidence_score}, performed_by='system')
            else:
                AuditLog.objects.create(entity_type='normalized_play', entity_id=str(np.id), action='unmatched', payload={'claim_id': match.get('claim_id')}, performed_by='system')

    job.status = 'succeeded'
    job.save()
    return {'status': 'ok', 'job_id': str(job.id)}
