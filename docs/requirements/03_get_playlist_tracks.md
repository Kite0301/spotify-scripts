# 03_プレイリストの楽曲を取得

## 前提

- 以下の要件を満たすPythonスクリプトを `/scripts` 内に作成してください
- スクリプトのファイル名はこのファイル名と同じ（拡張子を `.md` から `.py` に変更）にしてください
- CSVファイルなどのアウトプアウトを作成する場合は、 `outputs/（スクリプト名）` 配下に保存してください

## 要件

- `outputs/02_running_playlists/running_playlists.csv` をインプットデータとして利用する
- 上記CSVに記載されたプレイリストIDを元に、プレイリストに含まれる全ての楽曲を取得する
- 取得した楽曲情報を元に、`outputs/03_get_playlist_tracks/all_playlist_tracks.csv` という単一のCSVファイルに出力する
- 出力するCSVのヘッダーは `playlist_id,playlist_name,track_id,track_name,artist_name,album_name` とする
