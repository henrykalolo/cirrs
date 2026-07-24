from rest_framework import permissions, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import IngestionSource
from .serializers import IngestionSourceSerializer


class SourceListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    queryset = IngestionSource.objects.all().order_by('-created_at')
    serializer_class = IngestionSourceSerializer


class SourceDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]
    queryset = IngestionSource.objects.all()
    serializer_class = IngestionSourceSerializer
