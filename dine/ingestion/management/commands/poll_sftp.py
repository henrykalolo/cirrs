import os
import tempfile
import hashlib
from django.core.management.base import BaseCommand
from ingestion.models import IngestionSource, IngestionJob, RawUsageFile
import paramiko


class Command(BaseCommand):
    help = 'Poll configured SFTP sources and download new CSVs into ingestion jobs'

    def handle(self, *args, **options):
        sources = IngestionSource.objects.filter(type='dsp')
        for src in sources:
            conn = src.connection or {}
            host = conn.get('host')
            port = conn.get('port', 22)
            username = conn.get('username')
            password = conn.get('password')
            remote_path = conn.get('remote_path', '.')

            if not host or not username:
                self.stdout.write(self.style.WARNING(f"Skipping source {src.name}: missing host/username"))
                continue

            try:
                transport = paramiko.Transport((host, port))
                transport.connect(username=username, password=password)
                sftp = paramiko.SFTPClient.from_transport(transport)
                for filename in sftp.listdir(remote_path):
                    if not filename.lower().endswith('.csv'):
                        continue
                    remote_file = os.path.join(remote_path, filename)
                    with tempfile.NamedTemporaryFile(delete=False) as tmp:
                        sftp.get(remote_file, tmp.name)
                        tmp.flush()
                        with open(tmp.name, 'rb') as fh:
                            content = fh.read()
                        sha = hashlib.sha256(content).hexdigest()
                        job = IngestionJob.objects.create(ingestion_source=src, file_name=filename, file_path=remote_file, status='downloaded')
                        rf = RawUsageFile.objects.create(ingestion_job=job, sha256=sha, size_bytes=len(content), storage_path=f'sftp://{host}{remote_file}')
                        raw_text = content.decode('utf-8')
                        reader = csv.DictReader(io.StringIO(raw_text))
                        for i, row in enumerate(reader, start=1):
                            RawUsageRow.objects.create(raw_file=rf, row_number=i, payload=row)
                        self.stdout.write(self.style.SUCCESS(f"Downloaded {filename} for source {src.name} -> job {job.id}"))
                sftp.close()
                transport.close()
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error polling {src.name}: {e}"))
