from extract.sec_api_extract import extract_sec_companies
from transform.filings_transform import transform_sec_companies
from load.mysql_load import load_to_mysql

def run_pipeline():
    # 1. Extract
    df_raw = extract_sec_companies("nasdaq")
    
    # 2. Transform
    df_clean = transform_sec_companies(df_raw)
    
    # 3. Load
    load_to_mysql(df_clean, "dim_companies")

if __name__ == "__main__":
    run_pipeline()
