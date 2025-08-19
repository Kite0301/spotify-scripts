import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv

load_dotenv()

def main():
    client_id = os.getenv("SPOTIFY_CLIENT_ID")
    client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")

    if not client_id or not client_secret:
        print("Spotify API credentials not found in .env file.")
        return

    client_credentials_manager = SpotifyClientCredentials(client_id=client_id, client_secret=client_secret)
    sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)

    artist_id = '449AEgfeOxqAuRn0uX6l3u'

    try:
        artist = sp.artist(artist_id)
        print("Artist Information:")
        print(f"  Name: {artist['name']}")
        print(f"  Genres: {', '.join(artist['genres'])}")
        print(f"  Followers: {artist['followers']['total']}")

        top_tracks = sp.artist_top_tracks(artist_id)
        print("\nTop 3 Tracks:")
        for i, track in enumerate(top_tracks['tracks'][:3]):
            print(f"  {i+1}. {track['name']}")

    except spotipy.exceptions.SpotifyException as e:
        print(f"Error accessing Spotify API: {e}")

if __name__ == '__main__':
    main()
