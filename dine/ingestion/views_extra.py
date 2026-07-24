from datetime import date
from rest_framework import permissions, generics
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework.throttling import UserRateThrottle
from rest_framework.views import APIView
from .models import NormalizedPlay, DistributionBatch, DistributionLine
from .serializers import DistributionRequestSerializer, SummaryRequestSerializer, DistributionBatchSerializer, DistributionLineSerializer
from .distribution import prepare_distribution_lines, submit_distribution


class DistributionPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100


class DistributionView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    throttle_classes = [UserRateThrottle]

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
                'normalized_play_ids': [str(p.id)],
            }
            for p in plays
        ])
        result = submit_distribution(lines, reporting_period=reporting_period, created_by=request.user.username)
        return Response({'status': result['status'], 'distribution_id': result['distribution_id'], 'lines': result['lines']}, status=status.HTTP_200_OK)


class DistributionBatchListView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    queryset = DistributionBatch.objects.all().order_by('-created_at')
    serializer_class = DistributionBatchSerializer
    pagination_class = DistributionPagination


class DistributionLineListView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = DistributionLineSerializer
    pagination_class = DistributionPagination

    def get_queryset(self):
        batch_id = self.kwargs.get('batch_id')
        return DistributionLine.objects.filter(batch_id=batch_id).order_by('-created_at')


class TransparencySummaryView(generics.ListAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = SummaryRequestSerializer
    pagination_class = None

    def get(self, request, *args, **kwargs):
        reporting_period = request.query_params.get('reporting_period')
        plays = NormalizedPlay.objects.filter(matched=True)
        if reporting_period:
            plays = plays.filter(reporting_period=reporting_period)
        total_collected = sum(p.play_count for p in plays)
        total_distributed = sum(p.play_count * (p.source.config or {}).get('distribution_rate', 0.0001) for p in plays)
        return Response({'reporting_period': reporting_period, 'total_collected_play_count': total_collected, 'total_distributed_amount': total_distributed})
