# Spotifyスクリプトの技術要件

このドキュメントでは、このプロジェクトでSpotifyスクリプトを作成および実行するための共通の技術要件について概説します。

## 環境設定

すべてのPythonスクリプトは、依存関係を管理し、システム全体のパッケージとの競合を避けるために、仮想環境内で開発および実行する必要があります。

### 仮想環境

このプロジェクトでは `venv` という名前の仮想環境が使用されます。作成してアクティブ化するには、次のコマンドを使用します。

```bash
# 仮想環境の作成
python3 -m venv venv

# 仮想環境のアクティブ化
source venv/bin/activate
```

### 依存関係

スクリプトが正しく機能するには、次のPythonライブラリが必要です。これらは、アクティブ化された仮想環境内にインストールする必要があります。

- `spotipy`: Spotify Web API用の軽量Pythonライブラリ。
- `python-dotenv`: `.env` ファイルから環境変数を管理するためのライブラリ。

これらの依存関係をインストールするには、次のコマンドを使用します。

```bash
pip install spotipy python-dotenv
```

## 環境変数

Spotify Web APIにアクセスするには、API認証情報を提供する必要があります。これらは、プロジェクトのルートディレクトリにある `.env` ファイルに保存する必要があります。

`.env` ファイルを作成し、次の変数を追加します。

```
SPOTIFY_CLIENT_ID=your_client_id_here
SPOTIFY_CLIENT_SECRET=your_client_secret_here
SPOTIFY_REDIRECT_URI=http://localhost:8888/callback
```

プレースホルダーの値を実際のSpotifyアプリケーションの認証情報に置き換えてください。