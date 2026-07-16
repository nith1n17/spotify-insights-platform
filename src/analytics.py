from database import get_connection

def get_album_runtime(album_id):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT
    ROUND(SUM(duration_minutes),2)
    FROM tracks
    WHERE album_id=%s
    """

    cursor.execute(query, (album_id,))

    runtime = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return runtime

def get_average_track_duration(album_id):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT
    ROUND(AVG(duration_minutes),2)
    FROM tracks
    WHERE album_id=%s
    """

    cursor.execute(query, (album_id,))

    average_duration = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return average_duration

def get_longest_track(album_id):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT
    track_name,
    duration_minutes
    FROM tracks
    WHERE album_id=%s
    ORDER BY duration_minutes DESC
    LIMIT 1
    """

    cursor.execute(query, (album_id,))

    longest_track = cursor.fetchone()

    cursor.close()
    connection.close()

    return longest_track

def get_shortest_track(album_id):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT
    track_name,
    duration_minutes
    FROM tracks
    WHERE album_id=%s
    ORDER BY duration_minutes ASC
    LIMIT 1
    """

    cursor.execute(query, (album_id,))

    shortest_track = cursor.fetchone()

    cursor.close()
    connection.close()

    return shortest_track

def get_explicit_percentage(album_id):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT
    ROUND(
        SUM(explicit = 1) * 100.0 / COUNT(*),
        2
    )
    FROM tracks
    WHERE album_id=%s
    """

    cursor.execute(query, (album_id,))

    explicit_percentage = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return explicit_percentage