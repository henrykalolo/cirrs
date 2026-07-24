import pytest
from unittest.mock import patch
from ingestion.parsers.spotify import parse_row as spotify_parse
from ingestion.parsers.youtube import parse_row as youtube_parse
from ingestion.parsers.apple_music import parse_row as apple_parse


@pytest.mark.parametrize("parser,row,expected_isrc", [
    (spotify_parse, {'isrc': 'ISRC1', 'artist_name': 'A', 'track_name': 'T'}, 'ISRC1'),
    (youtube_parse, {'isrc': 'ISRC2', 'artist': 'A', 'title': 'T'}, 'ISRC2'),
    (apple_parse, {'isrc': 'ISRC3', 'artist_name': 'A', 'song': 'T'}, 'ISRC3'),
])
def test_parser_isrc_extraction(parser, row, expected_isrc):
    result = parser(row)
    assert result['isrc'] == expected_isrc


@pytest.mark.parametrize("parser,row,expected_plays", [
    (spotify_parse, {'isrc': '1', 'artist': 'A', 'track': 'T', 'streams': '10'}, 10),
    (youtube_parse, {'isrc': '1', 'artist': 'A', 'title': 'T', 'views': '25'}, 25),
    (apple_parse, {'isrc': '1', 'artist': 'A', 'song': 'T', 'play_count': '5'}, 5),
])
def test_parser_play_count(parser, row, expected_plays):
    result = parser(row)
    assert result['plays'] == expected_plays


def test_youtube_parser_defaults_duration_none():
    row = {'isrc': '1', 'artist': 'A', 'title': 'T', 'views': '10'}
    result = youtube_parse(row)
    assert result['duration_ms'] is None


def test_apple_parser_defaults_duration_zero():
    row = {'isrc': '1', 'artist': 'A', 'song': 'T', 'play_count': '1'}
    result = apple_parse(row)
    assert result['duration_ms'] == 0


def test_parsers_retain_raw_payload():
    row = {'isrc': '1', 'artist': 'A', 'track': 'T', 'plays': '1'}
    assert 'raw' in spotify_parse(row)
    assert 'raw' in youtube_parse(row)
    assert 'raw' in apple_parse(row)