from django.contrib import admin
from .models import IngestionSource, IngestionJob, RawUsageFile, RawUsageRow, NormalizedPlay, UnmatchedClaim, AuditLog, DistributionBatch, DistributionLine

admin.site.register(IngestionSource)
admin.site.register(IngestionJob)
admin.site.register(RawUsageFile)
admin.site.register(RawUsageRow)
admin.site.register(NormalizedPlay)
admin.site.register(UnmatchedClaim)
admin.site.register(AuditLog)
admin.site.register(DistributionBatch)
admin.site.register(DistributionLine)
