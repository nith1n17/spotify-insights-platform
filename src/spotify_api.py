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

        "artist": album["artists"][0]["name"],
        "artist_id": album["artists"][0]["id"],

        "release_date": album.get("release_date"),
        "release_year": album.get("release_date", "")[:4],

        "total_tracks": album.get("total_tracks"),

        "album_type": album.get("album_type"),

        "label": album.get("label", "Unknown"),

        "spotify_url": album.get("external_urls", {}).get("spotify"),

        "album_cover": (
            album["images"][0]["url"]
            if album.get("images")
            else None
        )
    }

    return album_info


def get_album_tracks(album_id):
    """
    Fetch all tracks from a Spotify album.
    """

    album = sp.album(album_id)

    tracks = []

    for track in album["tracks"]["items"]:

        tracks.append(
            {
                "track_id": track.get("id"),
                "track_name": track.get("name"),
                "track_number": track.get("track_number"),
                "duration_minutes": round(
                    track.get("duration_ms", 0) / 60000,
                    2
                ),
                "explicit": track.get("explicit")
            }
        )

    return tracks


def get_artist(artist_id):
    """
    Fetch artist metadata.
    """

    artist = sp.artist(artist_id)

    print("\n========== ARTIST RESPONSE ==========")
    print(type(artist))
    print(artist)
    print("=====================================\n")

    return {
        "artist_id": artist.get("id"),
        "artist_name": artist.get("name"),
        "followers": artist.get("followers", {}).get("total", 0),
        "genres": artist.get("genres", []),
        "popularity": artist.get("popularity", 0),
        "spotify_url": artist.get("external_urls", {}).get("spotify")
    }