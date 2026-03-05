# Simple Chat (OpenAI + Streamlit + FastAPI)

OpenAI の API を使った、超シンプルなチャット用 **API** と **Streamlit Webアプリ** のサンプルです。

## 構成

- `api.py` : FastAPI ベースのバックエンドAPI
  - `POST /chat` に `{"message": "質問内容"}` を投げると、OpenAI へ問い合わせて `{"reply": "回答"}` を返します。
- `app.py` : Streamlit フロントエンド
  - テキストを入力してボタンを押すだけで、バックエンドAPI経由で OpenAI に問い合わせて結果を表示します。

## 事前準備

1. Python の仮想環境を作成 & 有効化（任意ですが推奨）
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
   ```

2. 依存パッケージのインストール
   ```bash
   pip install -r requirements.txt
   ```

3. OpenAI APIキーの設定
   環境変数 `OPENAI_API_KEY` に API キーを設定してください。
   ```bash
   export OPENAI_API_KEY="あなたのAPIキー"  # Windows(PowerShell): $Env:OPENAI_API_KEY="..."
   ```

## 起動方法

### 1. APIサーバーの起動 (FastAPI)

別のターミナルで、プロジェクトディレクトリに移動してから:

```bash
uvicorn api:app --reload --port 8000
```

これで `http://localhost:8000/chat` に対して `POST` が受けられるようになります。

### 2. Streamlitアプリの起動

別ターミナルで:

```bash
streamlit run app.py
```

ブラウザが立ち上がるので、テキストエリアに質問を入力して「送信」ボタンを押すと、回答が表示されます。

## APIの直接利用例（任意）

`curl` から直接 API を叩くこともできます:

```bash
curl -X POST http://localhost:8000/chat \\
  -H "Content-Type: application/json" \\
  -d '{"message": "こんにちは！"}'
```

## カスタマイズのヒント

- モデル名やシステムプロンプトは `api.py` 内の `chat` 関数で変更できます。
- Streamlit 側 (`app.py`) に履歴表示やチャットUIを追加して、会話型のインターフェースに拡張することも簡単です。