import re

from spotify_api import get_album

album_url = input("Enter Spotify Album URL: ")

album_id = re.search(
    r'album/([a-zA-Z0-9]+)',
    album_url
).group(1)

album = get_album(album_id)

print(album["name"])