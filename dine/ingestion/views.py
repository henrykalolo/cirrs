import hashlib
import csv
import io
import json
from django.utils import timezone
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions, serializers
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import IngestionSource, IngestionJob, RawUsageFile, RawUsageRow
from .tasks import process_uploaded_csv


class MRAIngestSerializer(serializers.Serializer):
    reporting_period = serializers.DateField(required=True)
    imports = serializers.ListField(child=serializers.DictField())


class MRAIngestView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, format=None):
        """Accept MRA import JSON payload and create ingestion job."""
        serializer = MRAIngestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        data = serializer.validated_data
        source, _ = IngestionSource.objects.get_or_create(name='mra', defaults={'type': 'mra'})
        job = IngestionJob.objects.create(
            ingestion_source=source,
            file_name='mra_api_payload',
            status='uploaded',
            received_at=timezone.now(),
            meta={'reporting_period': str(data['reporting_period'])}
        )

        content = json.dumps(data['imports']).encode('utf-8')
        sha = hashlib.sha256(content).hexdigest()
        raw_file = RawUsageFile.objects.create(
            ingestion_job=job,
            sha256=sha,
            size_bytes=len(content),
            storage_path=f"mra://{job.id}/payload.json"
        )

        for i, row in enumerate(data['imports'], start=1):
            RawUsageRow.objects.create(raw_file=raw_file, row_number=i, payload=row)

        process_uploaded_csv.delay(str(job.id))

        return Response({'job_id': str(job.id)}, status=status.HTTP_201_CREATED)


class CSVUploadView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, format=None):
        ingestion_source_id = request.data.get('ingestion_source')
        file = request.FILES.get('file')
        reporting_period = request.data.get('reporting_period')

        if not ingestion_source_id or not file:
            return Response({'detail': 'ingestion_source and file required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            source = IngestionSource.objects.get(id=ingestion_source_id)
        except IngestionSource.DoesNotExist:
            return Response({'detail': 'ingestion source not found'}, status=status.HTTP_404_NOT_FOUND)

        job = IngestionJob.objects.create(
            ingestion_source=source,
            file_name=file.name,
            status='pending',
            received_at=timezone.now(),
            meta={'reporting_period': reporting_period}
        )

        content = file.read()
        sha = hashlib.sha256(content).hexdigest()
        raw_file = RawUsageFile.objects.create(
            ingestion_job=job,
            sha256=sha,
            size_bytes=len(content),
            storage_path=f"local://{job.id}/{file.name}"
        )

        text = content.decode('utf-8')
        reader = csv.DictReader(io.StringIO(text))
        for i, row in enumerate(reader, start=1):
            RawUsageRow.objects.create(raw_file=raw_file, row_number=i, payload=row)

        job.status = 'uploaded'
        job.save()

        process_uploaded_csv.delay(str(job.id))

        return Response({'job_id': str(job.id)}, status=status.HTTP_201_CREATED)


class CookieTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        return token


class CookieTokenObtainPairView(TokenObtainPairView):
    serializer_class = CookieTokenObtainPairSerializer

    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        if response.status_code == status.HTTP_200_OK:
            refresh = response.data.get('refresh')
            if refresh:
                response.set_cookie(
                    key='cirrs_refresh',
                    value=refresh,
                    httponly=True,
                    secure=not settings.DEBUG,
                    samesite='Lax',
                    max_age=7 * 24 * 60 * 60,
                )
        return response


class CookieTokenRefreshView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request, *args, **kwargs):
        refresh_token = request.COOKIES.get('cirrs_refresh')
        if not refresh_token:
            return Response({'detail': 'Refresh token not found'}, status=status.HTTP_401_UNAUTHORIZED)
        try:
            refresh = RefreshToken(refresh_token)
            access = str(refresh.access_token)
            return Response({'access': access})
        except Exception:
            return Response({'detail': 'Invalid refresh token'}, status=status.HTTP_401_UNAUTHORIZED)


class LogoutView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request, *args, **kwargs):
        response = Response({'detail': 'Logged out'}, status=status.HTTP_200_OK)
        response.delete_cookie('cirrs_refresh')
        return response