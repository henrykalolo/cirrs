import uuid
from django.db import models


class IngestionSource(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200, unique=True)
    TYPE_CHOICES = [("dsp", "DSP"), ("broadcaster", "Broadcaster"), ("mra", "MRA"), ("other", "Other")]
    type = models.CharField(max_length=32, choices=TYPE_CHOICES, default="dsp")
    connection = models.JSONField(null=True, blank=True)
    config = models.JSONField(null=True, blank=True, default=dict)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class IngestionJob(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    ingestion_source = models.ForeignKey(IngestionSource, on_delete=models.CASCADE)
    file_name = models.TextField(null=True, blank=True)
    file_path = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=32, default="pending")
    received_at = models.DateTimeField(null=True, blank=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    meta = models.JSONField(null=True, blank=True)


class RawUsageFile(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    ingestion_job = models.ForeignKey(IngestionJob, on_delete=models.CASCADE, related_name="raw_files")
    sha256 = models.CharField(max_length=128, null=True, blank=True)
    size_bytes = models.BigIntegerField(null=True, blank=True)
    storage_path = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class RawUsageRow(models.Model):
    id = models.BigAutoField(primary_key=True)
    raw_file = models.ForeignKey(RawUsageFile, on_delete=models.CASCADE, related_name="rows")
    row_number = models.IntegerField()
    payload = models.JSONField()
    received_at = models.DateTimeField(auto_now_add=True)


class NormalizedPlay(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    ingestion_job = models.ForeignKey(IngestionJob, on_delete=models.CASCADE)
    raw_row = models.ForeignKey(RawUsageRow, on_delete=models.SET_NULL, null=True, blank=True)
    source = models.ForeignKey(IngestionSource, on_delete=models.CASCADE)
    recording_isrc = models.CharField(max_length=15, null=True, blank=True)
    composition_iswc = models.CharField(max_length=15, null=True, blank=True)
    artist_name = models.TextField(null=True, blank=True)
    track_title = models.TextField(null=True, blank=True)
    duration_ms = models.IntegerField(null=True, blank=True)
    play_count = models.BigIntegerField(default=0)
    reporting_period = models.DateField(null=True, blank=True)
    matched = models.BooleanField(default=False)
    wipocos_work_id = models.UUIDField(null=True, blank=True)
    matched_method = models.CharField(max_length=32, null=True, blank=True)
    confidence_score = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class UnmatchedClaim(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    normalized_play = models.ForeignKey(NormalizedPlay, on_delete=models.CASCADE)
    CLAIM_STATUS = [("open", "open"), ("in_review", "in_review"), ("resolved", "resolved"), ("rejected", "rejected")]
    claim_status = models.CharField(max_length=32, choices=CLAIM_STATUS, default="open")
    claim_ref = models.TextField(null=True, blank=True)
    notes = models.TextField(null=True, blank=True)
    assigned_to = models.UUIDField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class AuditLog(models.Model):
    id = models.BigAutoField(primary_key=True)
    entity_type = models.TextField()
    entity_id = models.TextField()
    action = models.TextField()
    payload = models.JSONField(null=True, blank=True)
    performed_by = models.TextField(null=True, blank=True)
    occurred_at = models.DateTimeField(auto_now_add=True)


class DistributionBatch(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    reporting_period = models.DateField()
    STATUS_CHOICES = [("pending", "pending"), ("processing", "processing"), ("completed", "completed"), ("failed", "failed")]
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default="pending")
    total_lines = models.IntegerField(default=0)
    total_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    created_by = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    meta = models.JSONField(null=True, blank=True)


class DistributionLine(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    batch = models.ForeignKey(DistributionBatch, on_delete=models.CASCADE, related_name="lines")
    wipocos_work_id = models.UUIDField(null=True, blank=True)
    play_count = models.BigIntegerField(default=0)
    source_name = models.CharField(max_length=200)
    reporting_period = models.DateField()
    rate = models.DecimalField(max_digits=10, decimal_places=6)
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    normalized_plays = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)
