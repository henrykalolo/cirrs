from .spotify import parse_row as parse_spotify_row
from .youtube import parse_row as parse_youtube_row
from .apple_music import parse_row as parse_apple_music_row

PARSER_REGISTRY = {
    'spotify': parse_spotify_row,
    'youtube': parse_youtube_row,
    'apple_music': parse_apple_music_row,
}


def get_parser(parser_name: str):
    if not parser_name:
        return parse_spotify_row
    return PARSER_REGISTRY.get(parser_name.lower(), parse_spotify_row)
