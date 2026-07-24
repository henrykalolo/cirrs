"""Spotify CSV parser: normalize Spotify report fields to our canonical payload."""
from typing import Dict


def parse_row(row: Dict[str, str]) -> Dict:
    # Example mapping for common Spotify-like CSVs
    return {
        'isrc': row.get('isrc') or row.get('ISRC'),
        'artist': row.get('artist_name') or row.get('artist') or row.get('Artist'),
        'track': row.get('track_name') or row.get('track') or row.get('title'),
        'plays': int(row.get('streams') or row.get('plays') or row.get('stream_count') or 0),
        'duration_ms': int(row.get('duration_ms') or row.get('duration') or 0),
        'raw': row,
    }
