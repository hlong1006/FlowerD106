import sys , os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
import pandas as pd 
from config.config import POLYGON_OHLC_KEY

API_KEY = os.getenv("POLYGON_OHLC_KEY")

def extract_polygon_ohlc():
    url_polygon_ohlc = "https://api.polygon.io/v2/aggs/ticker/AAPL/range/1/day/2023-01-09/2023-02-10?adjusted=true&sort=asc&limit=120&apiKey=API_KEY"

    respone_polygon_ohlc = requests.get(url_polygon_ohlc)
    if respone_polygon_ohlc.status_code != 200 :
        raise Exception(f"API_EEROOR : {respone_polygon_ohlc.text}")
    data_polygon_ohlc = respone_polygon_ohlc.json()
    df_polygon_ohlc = pd.DataFrame(data_polygon_ohlc)
    return df_polygon_ohlc
