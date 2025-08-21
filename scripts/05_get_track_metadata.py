import os
import csv
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get Spotify API credentials from environment variables
client_id = os.getenv("SPOTIFY_CLIENT_ID")
client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
redirect_uri = os.getenv("SPOTIFY_REDIRECT_URI")

# Check if credentials are set
if not client_id or not client_secret or not redirect_uri:
    print("Error: SPOTIFY_CLIENT_ID, and SPOTIFY_CLIENT_SECRET environment variables not set.")
    exit()

# Set up Spotipy with Client Credentials Flow (no user interaction needed)
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=client_id,
    client_secret=client_secret
))

# Input and output file paths
input_csv_path = "outputs/04_count_track_occurrences/song_counts.csv"
output_dir = "outputs/05_get_track_metadata"
output_csv_path = os.path.join(output_dir, "popular_songs_with_metadata.csv")

# Create the output directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)

OCCURRENCE_THRESHOLD = 5

def get_artist_genres(artist_ids):
    """
    Fetches genres for a list of artist IDs.
    Caches results to avoid redundant API calls.
    """
    genres_map = {}
    # Simple in-memory cache for artist genres
    if not hasattr(get_artist_genres, 'cache'):
        get_artist_genres.cache = {}

    uncached_artist_ids = [aid for aid in artist_ids if aid not in get_artist_genres.cache]

    if uncached_artist_ids:
        for i in range(0, len(uncached_artist_ids), 50): # Artists API supports up to 50 IDs
            batch_ids = uncached_artist_ids[i:i+50]
            try:
                artists_info = sp.artists(batch_ids)
                for artist in artists_info['artists']:
                    if artist and artist['id']:
                        get_artist_genres.cache[artist['id']] = ', '.join(artist['genres'])
            except spotipy.exceptions.SpotifyException as e:
                print(f"\nCould not fetch artist genres for batch starting at index {i}. Error: {e}")
            except Exception as e:
                print(f"\nAn unexpected error occurred while fetching artist genres for batch starting at index {i}: {e}")
    
    for aid in artist_ids:
        genres_map[aid] = get_artist_genres.cache.get(aid, '')
    return genres_map

def main():
    """
    Main function to get track metadata and artist genres for popular songs.
    """
    try:
        # Read the song counts and filter popular songs
        popular_songs = []
        with open(input_csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if int(row['total_occurrence_count']) >= OCCURRENCE_THRESHOLD:
                    popular_songs.append(row)
        
        if not popular_songs:
            print(f"No songs found with occurrence count >= {OCCURRENCE_THRESHOLD}.")
            return

        print(f"Found {len(popular_songs)} songs with occurrence count >= {OCCURRENCE_THRESHOLD}.")
        print("Fetching track metadata and artist genres...")

        # Get track IDs for the popular songs, filtering out any empty IDs
        track_ids = [song['representative_track_id'] for song in popular_songs if song['representative_track_id']]

        # Collect all unique artist IDs
        all_artist_ids = set()
        for song in popular_songs:
            # Assuming artist_name in song_counts.csv is a single artist name for simplicity
            # If it's comma-separated, we'd need to split it and get IDs for each.
            # For now, we'll fetch track details first to get artist IDs reliably.
            pass # We will get artist IDs from the full track object

        track_details_map = {}
        # Fetch track details in batches of 50 (sp.tracks supports up to 50 IDs)
        for i in range(0, len(track_ids), 50):
            batch_ids = track_ids[i:i+50]
            try:
                tracks_info = sp.tracks(batch_ids)
                for track in tracks_info['tracks']:
                    if track and track['id']:
                        track_details_map[track['id']] = track
                        for artist in track['artists']:
                            all_artist_ids.add(artist['id'])
                print(f"Fetched track details for {i + len(batch_ids)}/{len(track_ids)} tracks...", end='\r')
            except spotipy.exceptions.SpotifyException as e:
                print(f"\nCould not fetch track details for batch starting at index {i}. Error: {e}")
            except Exception as e:
                print(f"\nAn unexpected error occurred for track details batch starting at index {i}: {e}")
        
        print("\nFinished fetching track details. Fetching artist genres...")

        # Fetch artist genres
        artist_genres_map = get_artist_genres(list(all_artist_ids))
        print("Finished fetching artist genres. Writing to output file...")

        # Write the results to the output CSV
        with open(output_csv_path, 'w', newline='', encoding='utf-8') as f:
            # Define new header keys
            new_header_keys = ["popularity", "explicit", "duration_ms", "artist_genres"]
            # Get header from the first song, as it contains all original fields
            header = list(popular_songs[0].keys()) + new_header_keys
            writer = csv.DictWriter(f, fieldnames=header)
            writer.writeheader()

            for song in popular_songs:
                track_id = song['representative_track_id']
                track_detail = track_details_map.get(track_id)
                
                if track_detail:
                    song_with_metadata = song.copy()
                    song_with_metadata['popularity'] = track_detail.get('popularity')
                    song_with_metadata['explicit'] = track_detail.get('explicit')
                    song_with_metadata['duration_ms'] = track_detail.get('duration_ms')

                    # Collect genres for all artists of the track
                    genres_for_track = []
                    for artist in track_detail['artists']:
                        genres_for_track.append(artist_genres_map.get(artist['id'], ''))
                    song_with_metadata['artist_genres'] = ', '.join(filter(None, genres_for_track)) # Filter out empty strings

                    writer.writerow(song_with_metadata)

        print(f"Successfully created {output_csv_path}")

    except FileNotFoundError:
        print(f"Error: Input file not found at {input_csv_path}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()