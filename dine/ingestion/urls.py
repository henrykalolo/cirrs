from django.urls import path
from .views import CSVUploadView, MRAIngestView
from .claims_views import UnmatchedClaimListView, UnmatchedClaimDetailView
from .views_extra import DistributionView, TransparencySummaryView, DistributionBatchListView, DistributionLineListView
from .auth_views import RegisterView, PasswordResetRequestView, PasswordResetConfirmView
from .source_views import SourceListCreateView, SourceDetailView
from .play_views import NormalizedPlayListView, ExportPlaysCSVView
from .reconciliation_views import ReconciliationListView
from .bml_views import BroadcasterUploadValidationView, BMLDryRunView
from .audit_views import AuditLogExportView

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='auth-register'),
    path('auth/password-reset/', PasswordResetRequestView.as_view(), name='auth-password-reset'),
    path('auth/password-reset/confirm/', PasswordResetConfirmView.as_view(), name='auth-password-reset-confirm'),
    path('upload/csv/', CSVUploadView.as_view(), name='csv-upload'),
    path('mra/ingest/', MRAIngestView.as_view(), name='mra-ingest'),
    path('sources/', SourceListCreateView.as_view(), name='source-list'),
    path('sources/<uuid:pk>/', SourceDetailView.as_view(), name='source-detail'),
    path('plays/', NormalizedPlayListView.as_view(), name='plays-list'),
    path('reconciliation/', ReconciliationListView.as_view(), name='reconciliation'),
    path('claims/', UnmatchedClaimListView.as_view(), name='claims-list'),
    path('claims/<uuid:pk>/', UnmatchedClaimDetailView.as_view(), name='claims-detail'),
    path('distribution/', DistributionView.as_view(), name='distribution'),
    path('distribution/batches/', DistributionBatchListView.as_view(), name='distribution-batches'),
    path('distribution/batches/<uuid:batch_id>/lines/', DistributionLineListView.as_view(), name='distribution-lines'),
    path('transparency/', TransparencySummaryView.as_view(), name='transparency-summary'),
    path('export/plays/csv/', ExportPlaysCSVView.as_view(), name='export-plays-csv'),
    path('export/audit/csv/', AuditLogExportView.as_view(), name='export-audit-csv'),
    path('bml/validate/', BroadcasterUploadValidationView.as_view(), name='bml-validate'),
    path('bml/dry-run/', BMLDryRunView.as_view(), name='bml-dry-run'),
]
