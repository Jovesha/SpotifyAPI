"""
auth.py
-------
Handles logging into Spotify and returns an authenticated client.

We use the "Authorization Code Flow" (via spotipy's SpotifyOAuth helper).
This is the flow you use any time you need access to a *specific user's*
private data (like their top tracks) rather than just public data like
"search for a song".

How it works, step by step:
1. We ask Spotify for permission ("scopes") to read the user's top tracks.
2. spotipy opens a browser window where the user logs into Spotify and
   clicks "Agree".
3. Spotify redirects back to our redirect_uri with a temporary code.
4. spotipy exchanges that code for an access token behind the scenes.
5. That access token gets cached locally (in a file called .cache) so you
   don't have to log in again every time you run the script.
"""

import os
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth

# Load variables from the .env file into the environment.
load_dotenv()

# "Scopes" are the specific permissions we're asking the user to grant.
# Spotify requires you to list exactly what your app wants access to.
# Full list of scopes: https://developer.spotify.com/documentation/web-api/concepts/scopes
SCOPES = "user-top-read user-read-recently-played"


def get_spotify_client() -> spotipy.Spotify:
    """Authenticate the user and return a ready-to-use Spotify client."""

    client_id = os.getenv("SPOTIPY_CLIENT_ID")
    client_secret = os.getenv("SPOTIPY_CLIENT_SECRET")
    redirect_uri = os.getenv("SPOTIPY_REDIRECT_URI")

    if not all([client_id, client_secret, redirect_uri]):
        raise EnvironmentError(
            "Missing Spotify credentials. Did you copy .env.example to .env "
            "and fill in your Client ID / Secret? See the README for steps."
        )

    auth_manager = SpotifyOAuth(
        client_id=client_id,
        client_secret=client_secret,
        redirect_uri=redirect_uri,
        scope=SCOPES,
        cache_path=".cache",  # stores your token so you don't re-login every run
    )

    return spotipy.Spotify(auth_manager=auth_manager)
