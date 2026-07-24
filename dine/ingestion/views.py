import hashlib
import csv
import io
from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .serializers import RawUsageFileSerializer
from .models import IngestionSource, IngestionJob, RawUsageFile, RawUsageRow
from .tasks import process_uploaded_csv
from rest_framework import serializers


class MRAIngestSerializer(serializers.Serializer):
    reporting_period = serializers.DateField(required=True)
    imports = serializers.ListField(child=serializers.DictField())


class MRAIngestView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, format=None):
        """Accept MRA import JSON payload and create ingestion job.

        Expected JSON: { reporting_period: 'YYYY-MM-DD', imports: [ {device_type, quantity, levy_amount, ...}, ... ] }
        """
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

        # store payload as a raw file row
        import json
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

        # enqueue processing
        process_uploaded_csv.delay(str(job.id))

        return Response({'job_id': str(job.id)}, status=status.HTTP_201_CREATED)


class CSVUploadView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, format=None):
        # expected: ingestion_source (uuid), file (csv), reporting_period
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

        # store raw file in DB (small files) and compute sha256
        content = file.read()
        sha = hashlib.sha256(content).hexdigest()
        raw_file = RawUsageFile.objects.create(
            ingestion_job=job,
            sha256=sha,
            size_bytes=len(content),
            storage_path=f"local://{job.id}/{file.name}"
        )

        # parse CSV into raw rows
        text = content.decode('utf-8')
        reader = csv.DictReader(io.StringIO(text))
        rows = []
        for i, row in enumerate(reader, start=1):
            RawUsageRow.objects.create(raw_file=raw_file, row_number=i, payload=row)

        job.status = 'uploaded'
        job.save()

        # enqueue Celery task for processing
        process_uploaded_csv.delay(str(job.id))

        return Response({'job_id': str(job.id)}, status=status.HTTP_201_CREATED)
