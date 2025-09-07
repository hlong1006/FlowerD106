import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
import pandas as pd 
from config.config import ALPHA_VANTAGE_KEY

API_KEY = os.getenv("ALPHA_VANTAGE_KEY")

def extract_market_status():
    url_alpha_advantage_extract="https://www.alphavantage.co/query?function=MARKET_STATUS&apikey={API_KEY}"
    respone_alpha_advantage = requests.get(url_alpha_advantage_extract)

    if respone_alpha_advantage.status_code != 200:
        raise Exception(f"API_ERROR : {respone_alpha_advantage.text}")
    
    data_alpha_advantage = respone_alpha_advantage.json() 
    df_alpha_advantage = pd.DataFrame(data_alpha_advantage)

    return df_alpha_advantage

def extract_sentiment_status():
    url_alpha_advantage_extract="https://www.alphavantage.co/query?function=MARKET_STATUS&apikey={API_KEY}"
    respone_alpha_advantage = requests.get(url_alpha_advantage_extract)

    if respone_alpha_advantage.status_code != 200:
        raise Exception(f"API_ERROR : {respone_alpha_advantage.text}")
    
    data_alpha_advantage = respone_alpha_advantage.json() 
    df_alpha_advantage = pd.DataFrame(data_alpha_advantage)

    return df_alpha_advantage

if __name__ == "__main__":
    market_data = extract_market_status()
    print("Số lượng thị trường lấy được:", len(market_data.get("markets", [])))
    news_df = extract_sentiment_status()
    print("Số lượng tin tức lấy được:", len(news_df))
    

