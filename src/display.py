LINE = "-" * 40


def display_album(album):

    print("\nAlbum Details")
    print(LINE)

    for key, value in album.items():
        print(f"{key:<15}: {value}")


def display_analytics(
    runtime,
    average_duration,
    longest_track,
    shortest_track,
    explicit_percentage
):

    print("\nAlbum Analytics")
    print(LINE)

    print(f"Runtime              : {runtime} minutes")
    print(f"Average Track Length : {average_duration} minutes")
    print(f"Longest Track        : {longest_track[0]} ({longest_track[1]} min)")
    print(f"Shortest Track       : {shortest_track[0]} ({shortest_track[1]} min)")
    print(f"Explicit Songs       : {explicit_percentage}%")


def display_tracks(tracks):

    print("\nTracks")
    print(LINE)

    for track in tracks:
        print(f"{track['track_number']:>2}. {track['track_name']}")