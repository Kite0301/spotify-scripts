import os
import csv

# Input and output file paths
input_csv_path = "outputs/03_get_playlist_tracks/all_playlist_tracks.csv"
output_dir = "outputs/04_count_track_occurrences"
track_counts_csv_path = os.path.join(output_dir, "track_counts.csv")
song_counts_csv_path = os.path.join(output_dir, "song_counts.csv")

# Create the output directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)

def count_track_occurrences():
    """
    Counts track occurrences from the input CSV and returns a sorted list of tracks.
    """
    track_counts = {}
    total_lines = 0
    with open(input_csv_path, 'r', encoding='utf-8') as f:
        total_lines = sum(1 for line in f)

    with open(input_csv_path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader)
        track_id_index = header.index("track_id")
        track_name_index = header.index("track_name")
        artist_name_index = header.index("artist_name")
        album_name_index = header.index("album_name")

        for i, row in enumerate(reader, 1):
            if i % 1000 == 0:
                print(f"Processing line {i}/{total_lines}...", end='\r')

            track_id = row[track_id_index]
            if track_id in track_counts:
                track_counts[track_id]['occurrence_count'] += 1
            else:
                track_counts[track_id] = {
                    'track_name': row[track_name_index],
                    'artist_name': row[artist_name_index],
                    'album_name': row[album_name_index],
                    'occurrence_count': 1
                }
    
    print("\nFinished processing. Sorting track counts...")
    sorted_tracks = sorted(track_counts.items(), key=lambda item: item[1]['occurrence_count'], reverse=True)
    
    # Write track_counts.csv
    with open(track_counts_csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["track_id", "track_name", "artist_name", "album_name", "occurrence_count"])
        for track_id, data in sorted_tracks:
            writer.writerow([
                track_id,
                data['track_name'],
                data['artist_name'],
                data['album_name'],
                data['occurrence_count']
            ])
    print(f"Successfully created {track_counts_csv_path}")
    print(f"Found {len(track_counts)} unique tracks.")
    return sorted_tracks

def group_and_count_songs(sorted_tracks):
    """
    Groups tracks by song name and artist, and counts total occurrences.
    """
    print("\nGrouping tracks by song and artist...")
    song_groups = {}

    for track_id, data in sorted_tracks:
        artist_name = data['artist_name']
        track_name = data['track_name']
        occurrence_count = data['occurrence_count']
        
        song_key = (artist_name, track_name)

        if song_key not in song_groups:
            song_groups[song_key] = {
                'total_occurrence_count': 0, # The first one is the most frequent
                'representative_track_id': track_id 
            }
        
        song_groups[song_key]['total_occurrence_count'] += occurrence_count

    # Sort the song groups by total_occurrence_count
    sorted_songs = sorted(song_groups.items(), key=lambda item: item[1]['total_occurrence_count'], reverse=True)

    # Write song_counts.csv
    with open(song_counts_csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["artist_name", "track_name", "representative_track_id", "total_occurrence_count"])
        for (artist_name, track_name), data in sorted_songs:
            writer.writerow([
                artist_name,
                track_name,
                data['representative_track_id'],
                data['total_occurrence_count']
            ])
    print(f"Successfully created {song_counts_csv_path}")
    print(f"Found {len(song_groups)} unique songs.")

def main():
    """
    Main function to run the aggregation process.
    """
    try:
        sorted_tracks = count_track_occurrences()
        group_and_count_songs(sorted_tracks)
    except FileNotFoundError:
        print(f"Error: Input file not found at {input_csv_path}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
