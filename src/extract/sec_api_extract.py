import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import requests
import pandas as pd
from config.config import SEC_API_KEY


def extract_sec_companies(exchange="nasdaq"):   
    # URL có kèm API key
    url_sec_api_extract = f"https://api.sec-api.io/mapping/exchange/{exchange}?token={SEC_API_KEY}"
    # Gửi GET request
    response = requests.get(url_sec_api_extract)
    # Kiểm tra lỗi
    if response.status_code != 200:
        raise Exception(f"API error: {response.text}")
    # Parse JSON
    data = response.json()
    # Tạo DataFrame
    df_sec = pd.DataFrame(data)
    return df_sec


