"""Distribution integration.

This module prepares distribution lines and persists them as DistributionBatch /
DistributionLine records, then submits them for external processing.
"""
from typing import List, Dict
from django.db import transaction
from .models import NormalizedPlay, DistributionBatch, DistributionLine


def prepare_distribution_lines(normalized_plays: List[Dict]) -> List[Dict]:
    """Aggregate normalized plays into distribution lines."""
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


def submit_distribution(lines: List[Dict], reporting_period=None, created_by='system'):
    """Persist distribution lines and return a distribution batch reference."""
    if reporting_period is None:
        from datetime import date
        reporting_period = date.today()

    with transaction.atomic():
        batch = DistributionBatch.objects.create(
            reporting_period=reporting_period,
            total_lines=len(lines),
            created_by=created_by,
            meta={'status': 'submitted'},
        )
        total_amount = 0
        for line in lines:
            amount = float(line.get('amount', 0))
            total_amount += amount
            DistributionLine.objects.create(
                batch=batch,
                wipocos_work_id=line.get('wipocos_work_id'),
                play_count=line.get('play_count', 0),
                source_name=line.get('source', ''),
                reporting_period=line.get('reporting_period') or reporting_period,
                rate=line.get('distribution_rate', 0.0001),
                amount=amount,
                normalized_plays=line.get('normalized_play_ids', []),
            )
        batch.total_amount = total_amount
        batch.status = 'completed'
        batch.processed_at = batch.created_at
        batch.save()
    return {'status': 'ok', 'distribution_id': str(batch.id), 'lines': len(lines)}
