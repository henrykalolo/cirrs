import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dine_project.settings')

app = Celery('dine_project')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

app.conf.beat_schedule = {
    'poll-sftp-every-hour': {
        'task': 'ingestion.tasks.poll_sftp',
        'schedule': crontab(minute=0),
    },
}
