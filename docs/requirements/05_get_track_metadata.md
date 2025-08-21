# 05_楽曲メタデータとアーティストジャンルの取得

## 前提

- 以下の要件を満たすPythonスクリプトを `/scripts` 内に作成してください
- スクリプトのファイル名はこのファイル名と同じ（拡張子を `.md` から `.py` に変更）にしてください
- CSVファイルなどのアウトプットを作成する場合は、 `outputs/（スクリプト名）` 配下に保存してください

## 要件

- `outputs/04_count_track_occurrences/song_counts.csv` をインプットデータとして利用する
- `total_occurrence_count` が5以上の楽曲のみを対象とする
- 対象となる楽曲の `representative_track_id` を元に、Spotify APIから楽曲のフルオブジェクト（`popularity`, `explicit`, `duration_ms` など）を取得する
- 各楽曲のアーティスト情報からジャンルを取得する。アーティスト情報は重複するため、キャッシュしながら効率的に取得する。
- 取得したメタデータと元のCSVの情報を結合し、`outputs/05_get_track_metadata/popular_songs_with_metadata.csv` という新しいCSVファイルに出力する
- 出力するCSVのヘッダーは、元のCSVのヘッダー（`artist_name`, `track_name`, `representative_track_id`, `total_occurrence_count`）に加えて、以下のヘッダーを追加したものとする
  - `popularity`, `explicit`, `duration_ms`, `artist_genres` (カンマ区切り文字列), `release_date`
