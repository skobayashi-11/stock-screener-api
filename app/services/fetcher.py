import yfinance as yf  # yfinanceライブラリ（株価データ取得用）

def fetch_stock_price(symbol: str):  # 銘柄コード(symbol)を受け取る関数
    ticker = yf.Ticker(symbol)  # yfinanceのTickerオブジェクトを作成
    hist = ticker.history(period="1y")  # 過去1年分の株価データを取得

    if hist.empty:  # データが取得できなかった場合
        return {"symbol": symbol, "prices": []}  # 空のデータを返す

    # DataFrame(hist) を1行ずつ処理して、日付と終値だけ抽出
    prices = [
        {
            "date": str(idx.date()),  # 日付（DatetimeIndex → YYYY-MM-DD）
            "close": float(row["Close"])  # 終値（floatに変換）
        }
        for idx, row in hist.iterrows()  # DataFrameを1行ずつループ
    ]

    # React や他サービスが扱いやすい JSON 形式に整形して返す
    return {
        "symbol": symbol,  # 銘柄コード
        "prices": prices   # 日付と終値のリスト
    }