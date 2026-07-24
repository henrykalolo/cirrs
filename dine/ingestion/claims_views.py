from rest_framework import generics, permissions
from rest_framework.pagination import PageNumberPagination
from .models import UnmatchedClaim
from .claims_serializers import UnmatchedClaimSerializer
from .email_utils import send_claim_notification, send_claim_resolved_notification


class ClaimsPagination(PageNumberPagination):
    page_size = 25
    page_size_query_param = 'page_size'
    max_page_size = 100


class UnmatchedClaimListView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    queryset = UnmatchedClaim.objects.all().order_by('-created_at')
    serializer_class = UnmatchedClaimSerializer
    pagination_class = ClaimsPagination

    def perform_create(self, serializer):
        claim = serializer.save()
        send_claim_notification(claim)


class UnmatchedClaimDetailView(generics.RetrieveUpdateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    queryset = UnmatchedClaim.objects.all()
    serializer_class = UnmatchedClaimSerializer

    def perform_update(self, serializer):
        old_status = self.get_object().claim_status
        claim = serializer.save()
        new_status = claim.claim_status
        if old_status != new_status and new_status in ('resolved', 'rejected'):
            send_claim_resolved_notification(claim)
