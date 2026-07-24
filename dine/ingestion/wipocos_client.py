import os
import requests

WIPOCOS_API_URL = os.getenv('WIPOCOS_API_URL')
WIPOCOS_API_KEY = os.getenv('WIPOCOS_API_KEY')


def lookup(isrc=None, iswc=None, query=None):
    """Call WIPOCOS lookup API. Returns None or dict with wipocos_work_id and metadata.

    This is a thin client; in production handle retries, auth, timeouts.
    """
    if not WIPOCOS_API_URL:
        return None

    params = {}
    if isrc:
        params['isrc'] = isrc
    if iswc:
        params['iswc'] = iswc
    if query:
        params['q'] = query

    headers = {'Authorization': f'Bearer {WIPOCOS_API_KEY}'} if WIPOCOS_API_KEY else {}
    try:
        resp = requests.get(f"{WIPOCOS_API_URL}/api/lookup/", params=params, headers=headers, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            # expected: { 'wipocos_work_id': 'uuid', 'title': '', 'artist': '' }
            return data
    except requests.RequestException:
        return None
    return None
