from datetime import datetime
from io import StringIO
from django.http import HttpResponse
import csv as csv_mod
from rest_framework import permissions, generics
from rest_framework.pagination import PageNumberPagination
from .models import NormalizedPlay
from .serializers import NormalizedPlaySerializer


class PlaysPagination(PageNumberPagination):
    page_size = 25
    page_size_query_param = 'page_size'
    max_page_size = 100


class NormalizedPlayListView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = NormalizedPlaySerializer
    pagination_class = PlaysPagination

    def get_queryset(self):
        qs = NormalizedPlay.objects.all().order_by('-created_at')
        source_id = self.request.query_params.get('source_id')
        reporting_period = self.request.query_params.get('reporting_period')
        matched = self.request.query_params.get('matched')
        if source_id:
            qs = qs.filter(source_id=source_id)
        if reporting_period:
            qs = qs.filter(reporting_period=reporting_period)
        if matched is not None:
            qs = qs.filter(matched=(matched.lower() == 'true'))
        return qs


class ExportPlaysCSVView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = NormalizedPlaySerializer
    pagination_class = None

    def get_queryset(self):
        qs = NormalizedPlay.objects.all().order_by('-created_at')
        source_id = self.request.query_params.get('source_id')
        reporting_period = self.request.query_params.get('reporting_period')
        matched = self.request.query_params.get('matched')
        if source_id:
            qs = qs.filter(source_id=source_id)
        if reporting_period:
            qs = qs.filter(reporting_period=reporting_period)
        if matched is not None:
            qs = qs.filter(matched=(matched.lower() == 'true'))
        return qs

    def get(self, request, *args, **kwargs):
        qs = self.get_queryset()
        out = StringIO()
        writer = csv_mod.writer(out)
        writer.writerow(['id', 'source', 'artist', 'track', 'isrc', 'iswc', 'plays', 'period', 'matched', 'wipocos_work_id', 'confidence'])
        for p in qs:
            writer.writerow([
                str(p.id),
                p.source.name,
                p.artist_name,
                p.track_title,
                p.recording_isrc,
                p.composition_iswc,
                p.play_count,
                p.reporting_period,
                p.matched,
                p.wipocos_work_id,
                p.confidence_score,
            ])
        response = HttpResponse(out.getvalue(), content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="plays.csv"'
        return response
