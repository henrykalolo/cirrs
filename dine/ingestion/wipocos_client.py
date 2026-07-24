import os
import time
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

WIPOCOS_API_URL = os.getenv('WIPOCOS_API_URL')
WIPOCOS_API_KEY = os.getenv('WIPOCOS_API_KEY')

_session = requests.Session()
_retry = Retry(total=3, backoff_factor=1, status_forcelist=[502, 503, 504])
_session.mount('http://', HTTPAdapter(max_retries=_retry))
_session.mount('https://', HTTPAdapter(max_retries=_retry))


def lookup(isrc=None, iswc=None, query=None):
    """Call WIPOCOS lookup API with automatic retries.

    Returns None or dict with wipocos_work_id and metadata.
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
        resp = _session.get(
            f"{WIPOCOS_API_URL}/api/lookup/",
            params=params,
            headers=headers,
            timeout=10,
        )
        resp.raise_for_status()
        data = resp.json()
        return data
    except requests.RequestException:
        return None
