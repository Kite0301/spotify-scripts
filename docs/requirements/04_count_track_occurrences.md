# 04_楽曲の登場回数を集計

## 前提

- 以下の要件を満たすPythonスクリプトを `/scripts` 内に作成してください
- スクリプトのファイル名はこのファイル名と同じ（拡張子を `.md` から `.py` に変更）にしてください
- CSVファイルなどのアウトプットを作成する場合は、 `outputs/（スクリプト名）` 配下に保存してください

## 要件

- `outputs/03_get_playlist_tracks/all_playlist_tracks.csv` をインプットデータとして利用する
- 以下の2つの集計処理を行い、それぞれCSVファイルとして出力する

### 1. track_idごとの登場回数集計

- **処理内容:**
  - `track_id` ごとに登場回数をカウントする
- **出力ファイル:** `outputs/04_count_track_occurrences/track_counts.csv`
- **ヘッダー:** `track_id,track_name,artist_name,album_name,occurrence_count`
- **ソート順:** `occurrence_count` の降順（多い順）

### 2. 楽曲ごとの登場回数集計

- **処理内容:**
  - 上記の `track_counts.csv` の結果を利用し、「アーティスト名」と「曲名」のペアでグルーピングする
  - グループ内で `occurrence_count` を合算し、楽曲ごとの総登場回数を計算する
  - グループ内で最も `occurrence_count` が多い `track_id` を、その楽曲の「代表track_id」とする
- **出力ファイル:** `outputs/04_count_track_occurrences/song_counts.csv`
- **ヘッダー:** `artist_name,track_name,representative_track_id,total_occurrence_count`
- **ソート順:** `total_occurrence_count` の降順（多い順）
