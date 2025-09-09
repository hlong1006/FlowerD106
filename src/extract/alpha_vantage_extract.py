import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
import pandas as pd 
from config.config import ALPHA_VANTAGE_KEY


def extract_market_status():
    url = f"https://www.alphavantage.co/query?function=MARKET_STATUS&apikey={ALPHA_VANTAGE_KEY}"
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception(f"API_ERROR : {response.text}")

    data = response.json()
    markets = data.get("markets")
    if isinstance(markets, list):
        df = pd.DataFrame(markets)
    else:
        df = pd.DataFrame([data])
    return df


def extract_news_sentiment(tickers: str = "AAPL"):
    url = (
        f"https://www.alphavantage.co/query?function=NEWS_SENTIMENT&tickers={tickers}&apikey={ALPHA_VANTAGE_KEY}"
    )
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception(f"API_ERROR : {response.text}")

    data = response.json()
    feed = data.get("feed")
    if isinstance(feed, list):
        df = pd.DataFrame(feed)
    else:
        df = pd.DataFrame([data])
    return df


if __name__ == "__main__":
    market_df = extract_market_status()
    print("records in market status:", len(market_df))
    news_df = extract_news_sentiment()
    print("records in news sentiment:", len(news_df))


