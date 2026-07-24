from datetime import date
from rest_framework import status, permissions, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import NormalizedPlay
from .serializers import DistributionRequestSerializer, SummaryRequestSerializer
from .distribution import prepare_distribution_lines, submit_distribution


class DistributionView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, format=None):
        serializer = DistributionRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        reporting_period = serializer.validated_data.get('reporting_period') or date.today()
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
        result = submit_distribution(lines)
        return Response({'status': result['status'], 'lines': result['lines']}, status=status.HTTP_200_OK)


class TransparencySummaryView(generics.ListAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = SummaryRequestSerializer

    def get(self, request, *args, **kwargs):
        reporting_period = request.query_params.get('reporting_period')
        plays = NormalizedPlay.objects.filter(matched=True)
        if reporting_period:
            plays = plays.filter(reporting_period=reporting_period)
        total_collected = sum(p.play_count for p in plays)
        total_distributed = sum(p.play_count * (p.source.config or {}).get('distribution_rate', 0.0001) for p in plays)
        return Response({'reporting_period': reporting_period, 'total_collected_play_count': total_collected, 'total_distributed_amount': total_distributed})
