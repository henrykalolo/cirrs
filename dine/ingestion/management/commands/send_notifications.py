from django.core.management.base import BaseCommand
from ingestion.email_utils import send_claim_notification, send_claim_resolved_notification
from ingestion.models import UnmatchedClaim


class Command(BaseCommand):
    help = 'Send email notifications for unmatched claims'

    def handle(self, *args, **options):
        open_claims = UnmatchedClaim.objects.filter(claim_status='open')
        for claim in open_claims:
            send_claim_notification(claim)
            self.stdout.write(f'Sent notification for {claim.claim_ref}')
        resolved = UnmatchedClaim.objects.filter(claim_status__in=['resolved', 'rejected'])
        for claim in resolved:
            send_claim_resolved_notification(claim)
            self.stdout.write(f'Sent resolved notification for {claim.claim_ref}')
        self.stdout.write(self.style.SUCCESS('Notifications processed'))
