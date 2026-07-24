import pytest
from unittest.mock import patch
from ingestion.services import match_play_to_wipocos
from ingestion.models import NormalizedPlay, IngestionSource, IngestionJob


@pytest.fixture
def source(db):
    return IngestionSource.objects.create(name='test_dsp', type='dsp', config={'match_threshold': 70})


@pytest.fixture
def job(db, source):
    return IngestionJob.objects.create(ingestion_source=source, file_name='test.csv', status='uploaded')


@pytest.fixture
def normalized_play(db, source, job):
    return NormalizedPlay.objects.create(
        ingestion_job=job,
        source=source,
        recording_isrc='USRC1234567',
        composition_iswc='',
        artist_name='Test Artist',
        track_title='Test Track',
        play_count=1,
        matched=False,
        matched_method=None,
        wipocos_work_id=None,
    )


def test_match_by_isrc_success(normalized_play):
    with patch('ingestion.services.wipocos_lookup', return_value={'wipocos_work_id': '00000000-0000-0000-0000-000000000001'}):
        result = match_play_to_wipocos(normalized_play)
    assert result['matched'] is True
    assert result['method'] == 'isrc'


def test_match_by_iswc_success(normalized_play):
    normalized_play.recording_isrc = None
    normalized_play.composition_iswc = 'T-0000000001'
    normalized_play.save()
    with patch('ingestion.services.wipocos_lookup', return_value={'wipocos_work_id': '00000000-0000-0000-0000-000000000002'}):
        result = match_play_to_wipocos(normalized_play)
    assert result['matched'] is True
    assert result['method'] == 'iswc'


def test_fuzzy_match_success(normalized_play):
    normalized_play.recording_isrc = None
    normalized_play.composition_iswc = None
    normalized_play.save()
    with patch('ingestion.services.wipocos_lookup', return_value={'wipocos_work_id': '00000000-0000-0000-0000-000000000003', 'title': 'Test Track', 'artist': 'Test Artist'}):
        result = match_play_to_wipocos(normalized_play)
    assert result['matched'] is True
    assert result['method'] == 'fuzzy'


def test_configurable_threshold_blocks_fuzzy_match(normalized_play):
    normalized_play.source.config = {'match_threshold': 99}
    normalized_play.source.save()
    normalized_play.recording_isrc = None
    normalized_play.composition_iswc = None
    normalized_play.save()
    with patch('ingestion.services.wipocos_lookup', return_value={'wipocos_work_id': '00000000-0000-0000-0000-000000000004', 'title': 'Totally Different', 'artist': 'Nobody'}):
        result = match_play_to_wipocos(normalized_play)
    assert result['matched'] is False
    assert result['claim_id'] is not None


def test_unmatched_creates_claim(normalized_play):
    normalized_play.recording_isrc = None
    normalized_play.composition_iswc = None
    normalized_play.save()
    with patch('ingestion.services.wipocos_lookup', return_value=None):
        result = match_play_to_wipocos(normalized_play)
    assert result['matched'] is False
    assert 'claim_id' in result