from rest_framework import permissions, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import IngestionSource
from .serializers import IngestionSourceSerializer
from .bml import calculate_bml


class BroadcasterUploadValidationView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, format=None):
        source_id = request.data.get('ingestion_source')
        file = request.FILES.get('file')
        if not source_id or not file:
            return Response({'detail': 'ingestion_source and file required'}, status=400)

        try:
            source = IngestionSource.objects.get(id=source_id, type='broadcaster')
        except IngestionSource.DoesNotExist:
            return Response({'detail': 'broadcaster source not found'}, status=404)

        content = file.read().decode('utf-8')
        lines = content.strip().splitlines()
        if len(lines) < 2:
            return Response({'detail': 'file appears empty'}, status=400)

        return Response({'status': 'valid', 'rows_detected': len(lines) - 1, 'source': source.name}, status=200)


class BMLDryRunView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, format=None):
        from .distribution import prepare_distribution_lines
        reporting_period = request.data.get('reporting_period')
        from datetime import date
        from .models import NormalizedPlay
        reporting_period = reporting_period or date.today()
        plays = NormalizedPlay.objects.filter(reporting_period=reporting_period, matched=True)
        lines = prepare_distribution_lines([
            {
                'wipocos_work_id': p.wipocos_work_id,
                'play_count': p.play_count,
                'source': p.source.name,
                'reporting_period': str(p.reporting_period),
                'distribution_rate': (p.source.config or {}).get('distribution_rate', 0.0001),
            }
            for p in plays
        ])
        result = calculate_bml(lines)
        total_amount = sum(l['amount'] for l in result)
        return Response({'status': 'dry_run', 'total_lines': len(result), 'total_amount': total_amount, 'lines': result})
