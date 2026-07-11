from database import get_connection

def insert_album(album):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO albums
    (
    album_id,
    album_name,
    artist_name,
    release_date,
    album_type,
    label_name,
    total_tracks
    )
    VALUES
    (%s,%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(
        query,
        (
            album["album_id"],
            album["album_name"],
            album["artist"],
            album["release_date"],
            album["album_type"],
            album["label"],
            album["total_tracks"]
        )
    )

    connection.commit()

    cursor.close()
    connection.close()


def insert_tracks(tracks, album_id):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO tracks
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