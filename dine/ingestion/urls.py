from django.urls import path
from .views import CSVUploadView, MRAIngestView
from .claims_views import UnmatchedClaimListView, UnmatchedClaimDetailView
from .views_extra import DistributionView, TransparencySummaryView

urlpatterns = [
    path('upload/csv/', CSVUploadView.as_view(), name='csv-upload'),
    path('mra/ingest/', MRAIngestView.as_view(), name='mra-ingest'),
    path('claims/', UnmatchedClaimListView.as_view(), name='claims-list'),
    path('claims/<uuid:pk>/', UnmatchedClaimDetailView.as_view(), name='claims-detail'),
    path('distribution/', DistributionView.as_view(), name='distribution'),
    path('transparency/', TransparencySummaryView.as_view(), name='transparency-summary'),
]
