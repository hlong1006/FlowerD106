import sys , os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
import pandas as pd 
from config.config import POLYGON_OHLC_KEY


def extract_polygon_ohlc(ticker: str = "AAPL", start_date: str = "2023-01-09", end_date: str = "2023-02-10"):
    url = (
        f"https://api.polygon.io/v2/aggs/ticker/{ticker}/range/1/day/{start_date}/{end_date}"
        f"?adjusted=true&sort=asc&limit=120&apiKey={POLYGON_OHLC_KEY}"
    )
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception(f"API_ERROR : {response.text}")
    data = response.json()

    results = data.get("results")
    if not results:
        # Return empty DataFrame with expected schema
        return pd.DataFrame(columns=[
            "ticker","t","o","h","l","c","v","n","vw","query_count","results_count"
        ])

    df = pd.DataFrame(results)

    # Attach metadata columns
    df["ticker"] = data.get("ticker", ticker)
    df["query_count"] = data.get("queryCount")
    df["results_count"] = data.get("resultsCount")

    # Normalize types for MySQL compatibility
    # t = epoch milliseconds; convert to ISO datetime string
    if "t" in df.columns:
        try:
            df["t"] = pd.to_datetime(df["t"], unit="ms", utc=True)
        except Exception:
            pass

    numeric_cols = [col for col in ["o","h","l","c","v","n","vw","query_count","results_count"] if col in df.columns]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Ensure column order is consistent
    preferred_order = ["ticker","t","o","h","l","c","v","n","vw","query_count","results_count"]
    ordered_cols = [c for c in preferred_order if c in df.columns] + [c for c in df.columns if c not in preferred_order]
    df = df[ordered_cols]

    return df
