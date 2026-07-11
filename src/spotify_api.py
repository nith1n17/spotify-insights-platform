import spotipy
from spotipy.oauth2 import SpotifyClientCredentials

from config import (
    SPOTIFY_CLIENT_ID,
    SPOTIFY_CLIENT_SECRET
)

sp = spotipy.Spotify(
    auth_manager=SpotifyClientCredentials(
        client_id=SPOTIFY_CLIENT_ID,
        client_secret=SPOTIFY_CLIENT_SECRET
    )
)


def get_album(album_id):
    """
    Fetch and return clean album metadata.
    """

    album = sp.album(album_id)

    album_info = {
        "album_id": album.get("id"),
        "album_name": album.get("name"),
        "artist": album["artists"][0]["name"] if album.get("artists") else "Unknown",
        "release_date": album.get("release_date"),
        "total_tracks": album.get("total_tracks"),
        "album_type": album.get("album_type"),
        "label": album.get("label", "Unknown")
    }

    return album_info

def get_album_tracks(album_id):
    """
    Fetch all tracks from a Spotify album.
    """

    album = sp.album(album_id)

    tracks = []

    for track in album["tracks"]["items"]:

        track_info = {
            "track_id": track.get("id"),
            "track_name": track.get("name"),
            "track_number": track.get("track_number"),
            "duration_minutes": round(track.get("duration_ms") / 60000, 2),
            "explicit": track.get("explicit")
        }

        tracks.append(track_info)

    return tracks