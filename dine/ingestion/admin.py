from django.contrib import admin
from .models import IngestionSource, IngestionJob, RawUsageFile, RawUsageRow, NormalizedPlay, UnmatchedClaim, AuditLog

admin.site.register(IngestionSource)
admin.site.register(IngestionJob)
admin.site.register(RawUsageFile)
admin.site.register(RawUsageRow)
admin.site.register(NormalizedPlay)
admin.site.register(UnmatchedClaim)
admin.site.register(AuditLog)
