"""Apple Music CSV parser."""
from typing import Dict


def parse_row(row: Dict[str, str]) -> Dict:
    return {
        'isrc': row.get('isrc') or row.get('ISRC'),
        'artist': row.get('artist') or row.get('artist_name'),
        'track': row.get('song') or row.get('track') or row.get('title'),
        'plays': int(row.get('play_count') or row.get('plays') or 0),
        'duration_ms': int(row.get('duration_ms') or 0),
        'raw': row,
    }
