import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from dotenv import load_dotenv
import csv

load_dotenv()

def main():
    client_id = os.getenv("SPOTIFY_CLIENT_ID")
    client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")

    if not client_id or not client_secret:
        print("Spotify API credentials not found in .env file.")
        return

    client_credentials_manager = SpotifyClientCredentials(client_id=client_id, client_secret=client_secret)
    sp = spotipy.Spotify(client_credentials_manager=client_credentials_manager)

    search_query = 'ランニング'
    market = 'JP'
    all_playlists = []
    total_limit = 1000

    results = sp.search(q=search_query, type='playlist', market=market, limit=50)
    playlists_page = results['playlists']
    all_playlists.extend(playlists_page['items'])

    while playlists_page['next'] and len(all_playlists) < total_limit:
        results = sp.next(playlists_page)
        playlists_page = results['playlists']
        all_playlists.extend(playlists_page['items'])

    output_dir = 'outputs/02_running_playlists'
    output_file = os.path.join(output_dir, 'running_playlists.csv')

    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Playlist Name', 'Playlist ID', 'Playlist URL', 'Owner Name', 'Owner URL', 'Track Count', 'Description'])

        for playlist in all_playlists:
            if playlist:
                writer.writerow([
                    playlist['name'],
                    playlist['id'],
                    playlist['external_urls']['spotify'],
                    playlist['owner']['display_name'],
                    playlist['owner']['external_urls']['spotify'],
                    playlist['tracks']['total'],
                    playlist['description']
                ])

    print(f"Successfully saved playlists to {output_file}")

if __name__ == '__main__':
    main()
