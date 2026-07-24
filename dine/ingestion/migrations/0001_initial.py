from django.db import migrations, models
import uuid


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='IngestionSource',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('name', models.CharField(max_length=200, unique=True)),
                ('type', models.CharField(choices=[('dsp', 'DSP'), ('broadcaster', 'Broadcaster'), ('mra', 'MRA'), ('other', 'Other')], default='dsp', max_length=32)),
                ('connection', models.JSONField(null=True, blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
        ),
        migrations.CreateModel(
            name='IngestionJob',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('file_name', models.TextField(null=True, blank=True)),
                ('file_path', models.TextField(null=True, blank=True)),
                ('status', models.CharField(default='pending', max_length=32)),
                ('received_at', models.DateTimeField(null=True, blank=True)),
                ('processed_at', models.DateTimeField(null=True, blank=True)),
                ('meta', models.JSONField(null=True, blank=True)),
                ('ingestion_source', models.ForeignKey(on_delete=models.deletion.CASCADE, to='ingestion.ingestionsource')),
            ],
        ),
        migrations.CreateModel(
            name='RawUsageFile',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('sha256', models.CharField(max_length=128, null=True, blank=True)),
                ('size_bytes', models.BigIntegerField(null=True, blank=True)),
                ('storage_path', models.TextField(null=True, blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('ingestion_job', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='raw_files', to='ingestion.ingestionjob')),
            ],
        ),
        migrations.CreateModel(
            name='RawUsageRow',
            fields=[
                ('id', models.BigAutoField(primary_key=True, serialize=False)),
                ('row_number', models.IntegerField()),
                ('payload', models.JSONField()),
                ('received_at', models.DateTimeField(auto_now_add=True)),
                ('raw_file', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='rows', to='ingestion.rawusagefile')),
            ],
        ),
        migrations.CreateModel(
            name='NormalizedPlay',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('recording_isrc', models.CharField(max_length=15, null=True, blank=True)),
                ('composition_iswc', models.CharField(max_length=15, null=True, blank=True)),
                ('artist_name', models.TextField(null=True, blank=True)),
                ('track_title', models.TextField(null=True, blank=True)),
                ('duration_ms', models.IntegerField(null=True, blank=True)),
                ('play_count', models.BigIntegerField(default=0)),
                ('reporting_period', models.DateField(null=True, blank=True)),
                ('matched', models.BooleanField(default=False)),
                ('wipocos_work_id', models.UUIDField(null=True, blank=True)),
                ('matched_method', models.CharField(max_length=32, null=True, blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('ingestion_job', models.ForeignKey(on_delete=models.deletion.CASCADE, to='ingestion.ingestionjob')),
                ('raw_row', models.ForeignKey(blank=True, null=True, on_delete=models.deletion.SET_NULL, to='ingestion.rawusagerow')),
                ('source', models.ForeignKey(on_delete=models.deletion.CASCADE, to='ingestion.ingestionsource')),
            ],
        ),
        migrations.CreateModel(
            name='UnmatchedClaim',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('claim_status', models.CharField(choices=[('open', 'open'), ('in_review', 'in_review'), ('resolved', 'resolved'), ('rejected', 'rejected')], default='open', max_length=32)),
                ('claim_ref', models.TextField(null=True, blank=True)),
                ('notes', models.TextField(null=True, blank=True)),
                ('assigned_to', models.UUIDField(null=True, blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('normalized_play', models.ForeignKey(on_delete=models.deletion.CASCADE, to='ingestion.normalizedplay')),
            ],
        ),
        migrations.CreateModel(
            name='AuditLog',
            fields=[
                ('id', models.BigAutoField(primary_key=True, serialize=False)),
                ('entity_type', models.TextField()),
                ('entity_id', models.TextField()),
                ('action', models.TextField()),
                ('payload', models.JSONField(null=True, blank=True)),
                ('performed_by', models.TextField(null=True, blank=True)),
                ('occurred_at', models.DateTimeField(auto_now_add=True)),
            ],
        ),
    ]
