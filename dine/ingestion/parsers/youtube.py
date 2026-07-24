"""YouTube reports parser."""
from typing import Dict


def parse_row(row: Dict[str, str]) -> Dict:
    # YouTube reports may include 'video_id' and 'views'
    return {
        'isrc': row.get('isrc'),
        'artist': row.get('artist') or row.get('uploader'),
        'track': row.get('title') or row.get('video_title'),
        'plays': int(row.get('views') or row.get('play_count') or 0),
        'duration_ms': None,
        'raw': row,
    }
