"""
main.py
-------
Run this file to:
  1. Log in to Spotify.
  2. Pull your top tracks, top artists, and recently played songs.
  3. Save all of it to CSV files in output/.
  4. Generate a few charts from the data, also saved in output/.

Usage:
    python main.py
"""

import os

from auth import get_spotify_client
from fetch_data import get_top_tracks, get_top_artists, get_recently_played
from visualize import plot_top_genres, plot_artist_popularity, plot_release_years

OUTPUT_DIR = "output"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("Logging in to Spotify (a browser window will open the first time)...")
    sp = get_spotify_client()

    print("Fetching your top tracks and artists...")
    top_tracks = get_top_tracks(sp, time_range="medium_term")
    top_artists = get_top_artists(sp, time_range="medium_term")
    recently_played = get_recently_played(sp)

    # --- Save raw data as CSVs so you can poke around in Excel/pandas later ---
    top_tracks.to_csv(f"{OUTPUT_DIR}/top_tracks.csv", index=False)
    top_artists.to_csv(f"{OUTPUT_DIR}/top_artists.csv", index=False)
    recently_played.to_csv(f"{OUTPUT_DIR}/recently_played.csv", index=False)
    print(f"Saved CSVs to {OUTPUT_DIR}/")

    # --- A few quick stats printed straight to the terminal ---
    print("\n--- Quick stats ---")
    print(f"Your #1 track right now: {top_tracks.iloc[0]['track_name']} by {top_tracks.iloc[0]['artist_name']}")
    print(f"Your #1 artist right now: {top_artists.iloc[0]['artist_name']}")
    print(f"Average popularity of your top tracks: {top_tracks['popularity'].mean():.1f} / 100")

    # --- Charts ---
    print("\nBuilding charts...")
    plot_top_genres(top_artists, f"{OUTPUT_DIR}/top_genres.png")
    plot_artist_popularity(top_artists, f"{OUTPUT_DIR}/artist_popularity.png")
    plot_release_years(top_tracks, f"{OUTPUT_DIR}/release_years.png")

    print("\nAll done! Check the output/ folder for your CSVs and charts.")


if __name__ == "__main__":
    main()
