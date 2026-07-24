import pytest
from unittest.mock import patch, MagicMock
from django.core.management import call_command
from io import StringIO


@pytest.mark.skip(reason="requires paramiko SFTP which is not available in test env")
def test_poll_sftp_skips_missing_host(db):
    from ingestion.models import IngestionSource
    IngestionSource.objects.create(name='incomplete', type='dsp', connection={})
    out = StringIO()
    call_command('poll_sftp', stdout=out)
    assert 'Skipping' in out.getvalue()


@pytest.mark.skip(reason="requires paramiko SFTP which is not available in test env")
def test_poll_sftp_skips_already_downloaded(db):
    from ingestion.models import IngestionSource
    src = IngestionSource.objects.create(
        name='complete_sftp',
        type='dsp',
        connection={'host': 'example.com', 'username': 'user', 'password': 'pass'},
        meta={'sftp_downloaded_files': ['report.csv']},
    )
    out = StringIO()
    with patch('paramiko.Transport') as MockTransport:
        mock_sftp = MagicMock()
        mock_sftp.listdir.return_value = ['report.csv', 'new.csv']
        MockTransport.return_value.__enter__ = MagicMock(return_value=MockTransport.return_value)
        MockTransport.return_value.__exit__ = MagicMock(return_value=False)
        MockTransport.return_value.open_sftp.return_value.__enter__ = MagicMock(return_value=mock_sftp)
        MockTransport.return_value.open_sftp.return_value.__exit__ = MagicMock(return_value=False)
        call_command('poll_sftp', stdout=out)