import re

from spotify_api import (
    get_album,
    get_album_tracks
)

from etl import (
    insert_album,
    insert_tracks
)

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

print("\nAlbum Details")
print("-" * 40)

for key, value in album.items():
    print(f"{key:<15}: {value}")

print("\nTracks")
print("-" * 40)

for track in tracks:
    print(f"{track['track_number']:>2}. {track['track_name']}")


print("\n")
print("=" * 50)
print("Album and tracks successfully inserted!")
print("=" * 50)