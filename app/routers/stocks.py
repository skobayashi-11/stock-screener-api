from fastapi import APIRouter  # FastAPIのルーター機能
from app.services.fetcher import fetch_stock_price  # fetcher関数を読み込み

router = APIRouter(
    prefix="/stocks",  # このルーター配下のURLは /stocks から始まる
    tags=["stocks"]    # Swagger UIでのカテゴリ名
)

@router.get("/{symbol}/prices")  # GET /stocks/{symbol}/prices のエンドポイント
def get_prices(symbol: str):  # URLの{symbol}をPythonの引数として受け取る
    return fetch_stock_price(symbol)  # fetcherを呼び出して結果を返す