from rest_framework import generics, permissions
from .models import UnmatchedClaim
from .claims_serializers import UnmatchedClaimSerializer


class UnmatchedClaimListView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    queryset = UnmatchedClaim.objects.all().order_by('-created_at')
    serializer_class = UnmatchedClaimSerializer


class UnmatchedClaimDetailView(generics.RetrieveUpdateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    queryset = UnmatchedClaim.objects.all()
    serializer_class = UnmatchedClaimSerializer
