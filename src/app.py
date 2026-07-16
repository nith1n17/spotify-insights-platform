import streamlit as st
import pandas as pd
import plotly.express as px

from services import process_album

st.set_page_config(
    page_title="Spotify Insights Platform",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 Spotify Insights Platform")
st.caption("Analyze Spotify albums with interactive analytics.")

album_url = st.text_input(
    "Spotify Album URL",
    placeholder="https://open.spotify.com/album/..."
)

analyze = st.button(
    "Analyze Album",
    width="stretch"
)

if analyze and album_url:

    with st.spinner("Fetching album data..."):
        data = process_album(album_url)

    album = data["album"]
    tracks = data["tracks"]

    runtime = data["runtime"]
    average = data["average"]
    longest = data["longest"]
    shortest = data["shortest"]
    explicit = data["explicit"]

    df = pd.DataFrame(tracks)

    st.success("Album loaded successfully.")

    # --------------------------------------------------------
    # HERO
    # --------------------------------------------------------

    cover_col, info_col = st.columns([1, 2])

    with cover_col:
        st.image(
            album["album_cover"],
            width="stretch"
        )

    with info_col:

        st.title(album["album_name"])
        st.subheader(album["artist"])

        left, right = st.columns(2)

        with left:
            st.markdown("**Release Date**")
            st.write(album["release_date"])

            st.markdown("**Tracks**")
            st.write(album["total_tracks"])

        with right:
            st.markdown("**Album Type**")
            st.write(album["album_type"].title())

            st.markdown("**Label**")
            st.write(album["label"])

        st.link_button(
            "🎵 Open in Spotify",
            album["spotify_url"]
        )

    # --------------------------------------------------------
    # ANALYTICS
    # --------------------------------------------------------

    st.divider()

    st.subheader("📊 Album Analytics")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Runtime", f"{runtime:.2f} min")
    c2.metric("Average", f"{average:.2f} min")
    c3.metric("Longest", f"{longest[1]:.2f} min")
    c4.metric("Shortest", f"{shortest[1]:.2f} min")
    c5.metric("Explicit", f"{explicit:.2f}%")

    # --------------------------------------------------------
    # SUMMARY
    # --------------------------------------------------------

    # --------------------------------------------------------
    # TRACK DURATION CHART
    # --------------------------------------------------------

    st.divider()

    st.subheader("📈 Track Duration Analysis")

    fig = px.bar(
        df,
        y="track_name",
        x="duration_minutes",
        orientation="h",
        color="duration_minutes",
        text="duration_minutes",
        color_continuous_scale="Viridis"
    )

    fig.update_traces(
        texttemplate="%{text:.2f} min",
        textposition="outside",
        hovertemplate="<b>%{y}</b><br>Duration: %{x:.2f} min<extra></extra>"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        coloraxis_showscale=False,
        height=650,
        margin=dict(
            l=20,
            r=20,
            t=40,
            b=20
        ),
        xaxis_title="Duration (Minutes)",
        yaxis_title=""
    )

    st.plotly_chart(
        fig,
        width="stretch",
        config={
            "displayModeBar": False
        }
    )

    st.divider()

    st.subheader("🎙 Explicit vs Clean Tracks")

    explicit_tracks = len(
        df[df["explicit"] == True]
    )

    clean_tracks = len(
        df[df["explicit"] == False]
    )

    pie = px.pie(
        names=["Explicit", "Clean"],
        values=[explicit_tracks, clean_tracks],
        color=["Explicit", "Clean"],
        color_discrete_map={
            "Explicit": "#E63946",
            "Clean": "#2ECC71"
        },
        hole=0.55
    )

    pie.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        showlegend=True,
        height=420
    )

    st.plotly_chart(
        pie,
        width="stretch",
        config={
            "displayModeBar": False
        }
    )


    st.divider()

    st.subheader("📝 Album Summary")

    with st.container(border=True):

        st.markdown(
            f"""
### {album["album_name"]}

This album contains **{album["total_tracks"]} tracks** with a total runtime of **{runtime:.2f} minutes**.

- **Average Track Length:** {average:.2f} minutes
- **Longest Track:** {longest[0]} ({longest[1]:.2f} min)
- **Shortest Track:** {shortest[0]} ({shortest[1]:.2f} min)
- **Explicit Tracks:** {explicit:.2f}%
"""
        )

    # --------------------------------------------------------
    # TRACK TABLE
    # --------------------------------------------------------

    st.divider()

    st.subheader("🎵 Track List")

    table = df[
        [
            "track_number",
            "track_name",
            "duration_minutes",
            "explicit"
        ]
    ].copy()

    table["explicit"] = table["explicit"].map(
{
    True: "🟥 Explicit",
    False: "🟩 Clean"
}
)

    table.columns = [
        "#",
        "Track",
        "Duration (min)",
        "Explicit"
    ]

    st.dataframe(
        table,
        width="stretch",
        hide_index=True
    )