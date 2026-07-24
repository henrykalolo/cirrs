from django.core.mail import send_mail
from django.conf import settings
from .models import UnmatchedClaim


def send_claim_notification(claim: UnmatchedClaim):
    if not claim.normalized_play:
        return
    subject = f"Unmatched claim: {claim.claim_ref}"
    body = (
        f"A new unmatched claim has been created.\n\n"
        f"Claim Ref: {claim.claim_ref}\n"
        f"Track: {claim.normalized_play.track_title}\n"
        f"Artist: {claim.normalized_play.artist_name}\n"
        f"Source: {claim.normalized_play.source.name}\n"
        f"Reporting Period: {claim.normalized_play.reporting_period}\n"
        f"Status: {claim.claim_status}\n"
    )
    send_mail(
        subject,
        body,
        settings.DEFAULT_FROM_EMAIL,
        [settings.DEFAULT_FROM_EMAIL],
        fail_silently=True,
    )


def send_claim_resolved_notification(claim: UnmatchedClaim):
    if not claim.normalized_play:
        return
    subject = f"Claim resolved: {claim.claim_ref}"
    body = (
        f"A claim has been resolved.\n\n"
        f"Claim Ref: {claim.claim_ref}\n"
        f"Track: {claim.normalized_play.track_title}\n"
        f"Artist: {claim.normalized_play.artist_name}\n"
        f"New Status: {claim.claim_status}\n"
        f"Notes: {claim.notes or '-'}\n"
    )
    send_mail(
        subject,
        body,
        settings.DEFAULT_FROM_EMAIL,
        [settings.DEFAULT_FROM_EMAIL],
        fail_silently=True,
    )
