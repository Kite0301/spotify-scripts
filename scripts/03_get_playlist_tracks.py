import os
import csv
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get Spotify API credentials from environment variables
client_id = os.getenv("SPOTIFY_CLIENT_ID")
client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")

# Check if credentials are set
if not client_id or not client_secret:
    print("Error: SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET environment variables not set.")
    exit()

# Set up Spotipy with client credentials flow
client_credentials_manager = SpotifyClientCredentials(client_id=client_id, client_secret=client_secret)
sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)

# Input and output file paths
input_csv_path = "outputs/02_running_playlists/running_playlists.csv"
output_dir = "outputs/03_get_playlist_tracks"
output_csv_path = os.path.join(output_dir, "all_playlist_tracks.csv")

# Create the output directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)

def get_playlist_tracks(playlist_id):
    """
    Retrieves all tracks from a playlist, handling pagination.
    """
    results = sp.playlist_tracks(playlist_id)
    tracks = results['items']
    while results['next']:
        results = sp.next(results)
        tracks.extend(results['items'])
    return tracks

def main():
    """
    Main function to read playlists from a CSV and fetch their tracks.
    """
    try:
        # Get total number of playlists for progress tracking
        with open(input_csv_path, 'r', encoding='utf-8') as infile:
            total_playlists = sum(1 for row in csv.reader(infile)) - 1 # Subtract header

        with open(output_csv_path, 'w', newline='', encoding='utf-8') as outfile:
            writer = csv.writer(outfile)
            writer.writerow(["playlist_id", "playlist_name", "track_id", "track_name", "artist_name", "album_name"])

            with open(input_csv_path, 'r', encoding='utf-8') as infile:
                reader = csv.reader(infile)
                header = next(reader)  # Skip header row
                
                try:
                    playlist_name_index = header.index("Playlist Name")
                    playlist_id_index = header.index("Playlist ID")
                except ValueError as e:
                    print(f"Error: Missing required column in CSV: {e}")
                    return

                for i, row in enumerate(reader, 1):
                    playlist_name = row[playlist_name_index]
                    playlist_id = row[playlist_id_index]

                    print(f"({i}/{total_playlists}) Fetching tracks for playlist: {playlist_name}")

                    try:
                        tracks = get_playlist_tracks(playlist_id)

                        for item in tracks:
                            track = item.get('track')
                            if track and track.get('id'):
                                track_id = track.get('id')
                                track_name = track.get('name', '')
                                album_name = track.get('album', {}).get('name', '')
                                artists = ', '.join(
                                    artist.get('name', '') for artist in track.get('artists', []) if artist and artist.get('name')
                                )
                                writer.writerow([playlist_id, playlist_name, track_id, track_name, artists, album_name])

                    except spotipy.exceptions.SpotifyException as e:
                        print(f"Error fetching playlist {playlist_name} (ID: {playlist_id}): {e}")
                    except Exception as e:
                        print(f"An error occurred while processing playlist {playlist_name}: {e}")

        print(f"\nSuccessfully created {output_csv_path}")

    except FileNotFoundError:
        print(f"Error: Input file not found at {input_csv_path}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()