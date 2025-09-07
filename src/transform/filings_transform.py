import pandas as pd

def transform_sec_companies(df):
    # Chọn các cột cần thiết
    df_clean = df[["ticker", "cik", "name", "exchange"]].copy()
    
    # Đổi tên cột cho chuẩn
    df_clean.rename(columns={
        "name": "companyName"
    }, inplace=True)
    
    # Bỏ null
    df_clean.dropna(inplace=True)
    
    return df_clean
