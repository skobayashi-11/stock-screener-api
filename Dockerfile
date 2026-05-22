# Python 3.11 の軽量イメージを使用
FROM python:3.11-slim

# コンテナ内の作業ディレクトリ
WORKDIR /app

# 依存パッケージ一覧をコピー
COPY requirements.txt .

# ライブラリをインストール
RUN pip install --no-cache-dir -r requirements.txt

# アプリのソースコードをコピー
COPY . .

# FastAPI を起動
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]