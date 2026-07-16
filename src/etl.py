from database import get_connection

def insert_album(album):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT IGNORE INTO albums
    (
    album_id,
    album_name,
    artist_name,
    release_date,
    release_year,
    album_type,
    label_name,
    total_tracks,
    spotify_url,
    album_cover
    )
    VALUES
    (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(
        query,
        (
            album["album_id"],
            album["album_name"],
            album["artist"],
            album["release_date"],
            album["release_year"],
            album["album_type"],
            album["label"],
            album["total_tracks"],
            album["spotify_url"],
            album["album_cover"]
        )
    )

    connection.commit()

    cursor.close()
    connection.close()


def insert_tracks(tracks, album_id):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT IGNORE INTO tracks
    (
    track_id,
    album_id,
    track_name,
    track_number,
    duration_minutes,
    explicit
    )
    VALUES
    (%s,%s,%s,%s,%s,%s)
    """

    for track in tracks:

        cursor.execute(
            query,
            (
                track["track_id"],
                album_id,
                track["track_name"],
                track["track_number"],
                track["duration_minutes"],
                track["explicit"]
            )
        )

    connection.commit()

    cursor.close()
    connection.close()