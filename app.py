import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="Spotify Analyzer", layout="wide")

# Load dataset
df = pd.read_csv("datasets/SpotifyFeatures.csv")

# Title
st.title("🎵 Spotify Analyzer Dashboard")

# Sidebar
st.sidebar.header("Filters")

# Genre filter
genres = df['genre'].unique()

selected_genre = st.sidebar.selectbox(
    "Select Genre",
    genres
)

# Filter data
filtered_df = df[df['genre'] == selected_genre]

# Dataset preview
st.subheader("Filtered Dataset")

st.dataframe(filtered_df.head())

# Top artists
st.subheader("Top Artists")

top_artists = filtered_df['artist_name']\
    .value_counts()\
    .head(10)

fig, ax = plt.subplots(figsize=(10,5))

top_artists.plot(kind='bar', ax=ax)

plt.xticks(rotation=45)

st.pyplot(fig)

# Popular songs
st.subheader("Most Popular Songs")

popular_songs = filtered_df[
    ['track_name', 'artist_name', 'popularity']
].sort_values(
    by='popularity',
    ascending=False
).head(10)

st.dataframe(popular_songs)
st.title("🎵 Spotify Analyzer Dashboard")
# KPI Metrics
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Songs",
    len(filtered_df)
)

col2.metric(
    "Unique Artists",
    filtered_df['artist_name'].nunique()
)

col3.metric(
    "Average Popularity",
    round(filtered_df['popularity'].mean(), 2)
)
st.subheader("Popularity Distribution")

fig3, ax3 = plt.subplots(figsize=(10,5))

filtered_df['popularity'].hist(ax=ax3)

st.pyplot(fig3)
st.subheader("Danceability vs Energy")

fig4, ax4 = plt.subplots(figsize=(10,5))

ax4.scatter(
    filtered_df['danceability'],
    filtered_df['energy']
)

ax4.set_xlabel("Danceability")
ax4.set_ylabel("Energy")

st.pyplot(fig4)
artist_search = st.sidebar.text_input(
    "Search Artist"
)
filtered_df = df[df['genre'] == selected_genre]
if artist_search:
    filtered_df = filtered_df[
        filtered_df['artist_name']
        .str.contains(
            artist_search,
            case=False
        )
    ]
    st.markdown("---")

st.markdown(
    "Built with Python, Streamlit, Pandas & Machine Learning 🚀"
)