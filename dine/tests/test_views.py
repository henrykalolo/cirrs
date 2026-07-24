import pytest
from unittest.mock import patch
from django.urls import reverse
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from ingestion.models import IngestionSource


@pytest.fixture
def api_client(db):
    client = APIClient()
    User = get_user_model()
    user = User.objects.create_user(username='testuser', password='testpass')
    client.force_authenticate(user=user)
    return client


@pytest.fixture
def source(db):
    return IngestionSource.objects.create(name='spotify_test', type='dsp')


@pytest.mark.django_db
def test_transparency_summary_public(api_client):
    url = reverse('transparency-summary')
    response = api_client.get(url)
    assert response.status_code == 200
    assert 'total_collected_play_count' in response.data
    assert 'total_distributed_amount' in response.data


@pytest.mark.django_db
def test_transparency_summary_with_period(api_client):
    url = reverse('transparency-summary')
    response = api_client.get(url, {'reporting_period': '2024-01-01'})
    assert response.status_code == 200


@pytest.mark.django_db
def test_csv_upload_creates_job_and_enqueues(api_client, source):
    with patch('ingestion.views.process_uploaded_csv.delay') as mock_task:
        csv_content = b'isrc,artist,track,streams,duration_ms\nUSRC1234567,Artist,Track,100,210000\n'
        uploaded_file = SimpleUploadedFile('test.csv', csv_content, content_type='text/csv')
        response = api_client.post(
            reverse('csv-upload'),
            {
                'ingestion_source': str(source.id),
                'file': uploaded_file,
            },
            format='multipart',
        )
        assert response.status_code in (200, 201)
        mock_task.assert_called_once()