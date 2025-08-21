import os
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get Spotify API credentials from environment variables
client_id = os.getenv("SPOTIFY_CLIENT_ID")
client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
redirect_uri = os.getenv("SPOTIFY_REDIRECT_URI")

# Check if credentials are set
if not client_id or not client_secret or not redirect_uri:
    print("Error: SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET, and SPOTIFY_REDIRECT_URI environment variables not set.")
    exit()

def main():
    """
    Main function to handle user authentication.
    """
    print("Attempting to authenticate...")
    try:
        # Request user-read-private scope to establish user context
        sp_oauth = SpotifyOAuth(
            client_id=client_id,
            client_secret=client_secret,
            redirect_uri=redirect_uri,
            scope="user-read-private"
        )

        # This will open a browser window for the user to log in and authorize.
        # It will also create a .cache file to store the token.
        token_info = sp_oauth.get_access_token(check_cache=False)

        if token_info:
            print("\nAuthentication successful!")
            print("Your authentication token has been cached in a file named .cache")
        else:
            print("\nAuthentication failed. Could not get token.")

    except Exception as e:
        print(f"\nAn error occurred during authentication: {e}")

if __name__ == "__main__":
    main()