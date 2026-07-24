"""Distribution integration placeholder.

This module is a bridge to WIPOCOS distribution engine. It prepares distribution lines
and submits them for allocation. Implementors must replace the `submit_distribution`
function with the real WIPOCOS API or direct DB integration.
"""
from typing import List, Dict


def prepare_distribution_lines(normalized_plays: List[Dict]) -> List[Dict]:
    """Aggregate normalized plays into distribution lines.

    Each line should reference `wipocos_work_id`, `play_count`, `source`, `reporting_period`, and computed `amount`.
    Distribution rates are source-configurable via `distribution_rate` on each play dict.
    """
    lines = []
    for p in normalized_plays:
        rate = p.get('distribution_rate', 0.0001)
        amount = p.get('play_count', 0) * rate
        lines.append({
            'wipocos_work_id': p.get('wipocos_work_id'),
            'play_count': p.get('play_count', 0),
            'source': p.get('source'),
            'reporting_period': p.get('reporting_period'),
            'amount': amount,
        })
    return lines


def submit_distribution(lines: List[Dict]):
    """Submit distribution to WIPOCOS - placeholder.

    Return structure: { 'status': 'ok', 'distribution_id': '...' }
    """
    # TODO: integrate with WIPOCOS distribution endpoint
    return {'status': 'stub', 'lines': len(lines)}
