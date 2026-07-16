import re

from spotify_api import (
    get_album,
    get_album_tracks,
    get_artist
)

from etl import (
    insert_album,
    insert_tracks
)

from analytics import (
    get_album_runtime,
    get_average_track_duration,
    get_longest_track,
    get_shortest_track,
    get_explicit_percentage
)

def process_album(album_url):

    album_id = re.search(
        r'album/([a-zA-Z0-9]+)',
        album_url
    ).group(1)

    album = get_album(album_id)

    artist_id = album["artist_id"]

    artist = get_artist(artist_id)

    print(album["artist_id"])

    tracks = get_album_tracks(album_id)

    insert_album(album)

    insert_tracks(
        tracks,
        album["album_id"]
    )

    runtime = get_album_runtime(album["album_id"])

    average = get_average_track_duration(
        album["album_id"]
    )

    longest = get_longest_track(
        album["album_id"]
    )

    shortest = get_shortest_track(
        album["album_id"]
    )

    explicit = get_explicit_percentage(
        album["album_id"]
    )

    return {
    "album": album,
    "artist": artist,
    "tracks": tracks,
    "runtime": runtime,
    "average": average,
    "longest": longest,
    "shortest": shortest,
    "explicit": explicit
    }