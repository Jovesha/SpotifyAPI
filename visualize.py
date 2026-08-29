"""
visualize.py
------------
Turns the DataFrames from fetch_data.py into charts saved as PNG files.
"""

import os
from collections import Counter

import matplotlib.pyplot as plt
import pandas as pd


def plot_top_genres(top_artists_df: pd.DataFrame, output_path: str, top_n: int = 10):
    """
    Each artist has a list of genres. We flatten all those lists together
    and count which genres show up most often across your top artists.
    """
    all_genres = []
    for genre_list in top_artists_df["genres"]:
        all_genres.extend(genre_list)

    genre_counts = Counter(all_genres).most_common(top_n)
    if not genre_counts:
        print("No genre data found — skipping genre chart.")
        return

    genres, counts = zip(*genre_counts)

    plt.figure(figsize=(9, 5))
    plt.barh(genres[::-1], counts[::-1], color="#1DB954")  # Spotify green
    plt.xlabel("Number of top artists in this genre")
    plt.title(f"Your Top {top_n} Genres")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Saved {output_path}")


def plot_artist_popularity(top_artists_df: pd.DataFrame, output_path: str, top_n: int = 15):
    """Bar chart of Spotify's popularity score (0-100) for your top artists."""
    subset = top_artists_df.sort_values("rank").head(top_n)

    plt.figure(figsize=(9, 6))
    plt.barh(subset["artist_name"][::-1], subset["popularity"][::-1], color="#1DB954")
    plt.xlabel("Spotify popularity score (0-100)")
    plt.title(f"Popularity of Your Top {top_n} Artists")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Saved {output_path}")


def plot_release_years(top_tracks_df: pd.DataFrame, output_path: str):
    """
    Histogram of what decade/year your favorite tracks were released.
    Are you all about new releases, or do you dig up old classics?
    """
    # release_date can be "YYYY", "YYYY-MM", or "YYYY-MM-DD" depending on the track
    years = top_tracks_df["release_date"].str[:4].astype(int)

    plt.figure(figsize=(9, 5))
    plt.hist(years, bins=range(years.min(), years.max() + 2), color="#1DB954", edgecolor="white")
    plt.xlabel("Release year")
    plt.ylabel("Number of tracks in your top tracks")
    plt.title("When Were Your Favorite Songs Released?")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Saved {output_path}")
