from fastapi import FastAPI  # FastAPI本体
from app.routers import stocks  # stocksルーターを読み込み

app = FastAPI(
    title="Stock Screener API",  # Swagger UIのタイトル
    description="株価・指標・財務データを提供するAPI",  # Swaggerの説明文
    version="0.1.0"  # APIのバージョン
)

app.include_router(stocks.router)  # stocksルーターをFastAPIに登録