"""
fetch_data.py
-------------
Functions that call the Spotify Web API and turn the JSON responses into
pandas DataFrames, which are much easier to analyze and plot.

Note: Spotify deprecated the audio-features endpoint (energy, danceability,
valence, etc.) for all new apps back in November 2024, so this project
sticks to endpoints that are still open to everyone: top tracks, top
artists, and recently played.
Docs: https://developer.spotify.com/documentation/web-api
"""

import pandas as pd
import spotipy


def get_top_tracks(sp: spotipy.Spotify, time_range: str = "medium_term", limit: int = 50) -> pd.DataFrame:
    """
    Fetch the user's top tracks.

    time_range options:
      - "short_term"  -> roughly last 4 weeks
      - "medium_term" -> roughly last 6 months
      - "long_term"   -> several years of listening history
    """
    results = sp.current_user_top_tracks(time_range=time_range, limit=limit)

    rows = []
    for rank, track in enumerate(results["items"], start=1):
        rows.append({
            "rank": rank,
            "track_name": track["name"],
            "artist_name": track["artists"][0]["name"],
            "album_name": track["album"]["name"],
            "release_date": track["album"]["release_date"],
            "popularity": track["popularity"],  # 0-100, Spotify's own metric
            "duration_ms": track["duration_ms"],
            "explicit": track["explicit"],
            "time_range": time_range,
        })

    return pd.DataFrame(rows)


def get_top_artists(sp: spotipy.Spotify, time_range: str = "medium_term", limit: int = 50) -> pd.DataFrame:
    """Fetch the user's top artists, including their genres."""
    results = sp.current_user_top_artists(time_range=time_range, limit=limit)

    rows = []
    for rank, artist in enumerate(results["items"], start=1):
        rows.append({
            "rank": rank,
            "artist_name": artist["name"],
            "genres": artist["genres"],  # a list, e.g. ["indie pop", "bedroom pop"]
            "popularity": artist["popularity"],
            "followers": artist["followers"]["total"],
            "time_range": time_range,
        })

    return pd.DataFrame(rows)


def get_recently_played(sp: spotipy.Spotify, limit: int = 50) -> pd.DataFrame:
    """Fetch the user's most recently played tracks (Spotify caps this at 50)."""
    results = sp.current_user_recently_played(limit=limit)

    rows = []
    for item in results["items"]:
        track = item["track"]
        rows.append({
            "track_name": track["name"],
            "artist_name": track["artists"][0]["name"],
            "played_at": item["played_at"],
            "popularity": track["popularity"],
        })

    return pd.DataFrame(rows)
