# Spotify Listening Stats

A small Python project that logs into your Spotify account, pulls your top
tracks/artists and recent listening history via the Spotify Web API, and
turns it into CSVs and charts.

Built as a first API/data project — mainly to learn OAuth, working with a
REST API, and doing basic analysis with pandas + matplotlib.

## What it does

- Authenticates with your Spotify account (OAuth2)
- Pulls:
  - Your top 50 tracks (last ~6 months)
  - Your top 50 artists, with genres
  - Your last 50 played tracks
- Saves everything to CSV in `output/`
- Generates 3 charts:
  - Your top genres
  - Popularity of your top artists
  - What years your favorite songs were released

> **Note:** This project doesn't use Spotify's old "audio features" endpoint
> (the one that gave you energy/danceability/valence scores) — Spotify
> deprecated it for all new apps in November 2024 and there's no official
> replacement. Everything here uses endpoints that are still open to
> everyone.

## Setup

### 1. Clone the repo and install dependencies

```bash
git clone https://github.com/YOUR_USERNAME/spotify-stats.git
cd spotify-stats
pip install -r requirements.txt
```

### 2. Create a Spotify API app

1. Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard) and log in.
2. Click **Create app**.
3. Fill in any name/description.
4. For **Redirect URI**, enter: `http://127.0.0.1:8888/callback`
   (this must match exactly what's in your `.env` file)
5. Save. On the app's settings page, you'll see your **Client ID**. Click
   **View client secret** to get your **Client Secret**.

### 3. Set up your credentials

Copy the example env file and fill in your own values:

```bash
cp .env.example .env
```

Then edit `.env`:

```
SPOTIPY_CLIENT_ID=your_client_id_here
SPOTIPY_CLIENT_SECRET=your_client_secret_here
SPOTIPY_REDIRECT_URI=http://127.0.0.1:8888/callback
```

`.env` is in `.gitignore` — never commit this file or your secrets will be
public on GitHub.

### 4. Run it

```bash
python main.py
```

The first time you run it, a browser window will open asking you to log in
to Spotify and approve access. After that, your login is cached locally
(in a `.cache` file) so you won't have to log in every time.

Check the `output/` folder afterward for your CSVs and PNG charts.

## Project structure

```
spotify-stats/
├── auth.py           # Handles Spotify OAuth login
├── fetch_data.py      # Functions that call the API and return DataFrames
├── visualize.py        # Functions that turn DataFrames into charts
├── main.py             # Runs the whole pipeline
├── requirements.txt
├── .env.example
└── .gitignore
```

## Ideas for extending this

Good next steps if you want to keep learning on top of this:

- Compare `short_term` vs `long_term` top tracks to see how your taste has
  changed recently vs. over years.
- Turn `recently_played` timestamps into a chart of what time of day you
  listen to music most.
- Build a simple Flask web app that shows this data on a webpage instead of
  as static files.
- Schedule the script to run weekly (e.g. with `cron` or GitHub Actions) and
  track how your top artists change over time.

## Tech used

- [Spotipy](https://spotipy.readthedocs.io/) — Python wrapper for the Spotify Web API
- [pandas](https://pandas.pydata.org/) — data handling
- [matplotlib](https://matplotlib.org/) — charts
- [python-dotenv](https://pypi.org/project/python-dotenv/) — loading API credentials from `.env`
