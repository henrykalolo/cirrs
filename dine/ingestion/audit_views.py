from django.http import HttpResponse
from rest_framework import permissions
from rest_framework.views import APIView
from .models import AuditLog
import csv as csv_mod
from io import StringIO


class AuditLogExportView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, *args, **kwargs):
        out = StringIO()
        writer = csv_mod.writer(out)
        writer.writerow(['id', 'entity_type', 'entity_id', 'action', 'payload', 'performed_by', 'occurred_at'])
        for log in AuditLog.objects.all().order_by('-occurred_at')[:10000]:
            writer.writerow([
                log.id,
                log.entity_type,
                log.entity_id,
                log.action,
                log.payload,
                log.performed_by,
                log.occurred_at,
            ])
        response = HttpResponse(out.getvalue(), content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="audit_log.csv"'
        return response
