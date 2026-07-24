from rest_framework import permissions, generics
from rest_framework.pagination import PageNumberPagination
from .models import NormalizedPlay
from .serializers import NormalizedPlaySerializer


class ReconciliationPagination(PageNumberPagination):
    page_size = 25
    page_size_query_param = 'page_size'
    max_page_size = 100


class ReconciliationListView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = NormalizedPlaySerializer
    pagination_class = ReconciliationPagination

    def get_queryset(self):
        qs = NormalizedPlay.objects.filter(matched=True, matched_method='fuzzy').order_by('confidence_score')
        min_conf = self.request.query_params.get('min_confidence')
        max_conf = self.request.query_params.get('max_confidence')
        if min_conf is not None:
            qs = qs.filter(confidence_score__gte=int(min_conf))
        if max_conf is not None:
            qs = qs.filter(confidence_score__lte=int(max_conf))
        return qs
