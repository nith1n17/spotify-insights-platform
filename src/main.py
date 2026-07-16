import re

from analytics import (
    get_album_runtime,
    get_average_track_duration,
    get_longest_track,
    get_shortest_track,
    get_explicit_percentage
)

from spotify_api import (
    get_album,
    get_album_tracks
)

from etl import (
    insert_album,
    insert_tracks
)

from display import (
    display_album,
    display_tracks,
    display_analytics
)

def main():

    album_url = input("Enter Spotify Album URL: ")

    album_id = re.search(
        r'album/([a-zA-Z0-9]+)',
        album_url
    ).group(1)

    album = get_album(album_id)
    tracks = get_album_tracks(album_id)

    insert_album(album)
    insert_tracks(
        tracks,
        album["album_id"]
    )

    runtime = get_album_runtime(album["album_id"])
    average_duration = get_average_track_duration(album["album_id"])
    longest_track = get_longest_track(album["album_id"])
    shortest_track = get_shortest_track(album["album_id"])
    explicit_percentage = get_explicit_percentage(album["album_id"])

    display_album(album)

    display_analytics(
        runtime,
        average_duration,
        longest_track,
        shortest_track,
        explicit_percentage
    )

    display_tracks(tracks)


if __name__ == "__main__":
    main()