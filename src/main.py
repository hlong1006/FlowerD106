from extract.sec_api_extract import extract_sec_companies
from extract.alpha_vantage_extract import extract_market_status, extract_news_sentiment
from extract.polygon_ohlc_extract import extract_polygon_ohlc
from load.mysql_load import load_to_mysql


def run_sec_companies_pipeline():
    df_raw = extract_sec_companies("nasdaq")
    load_to_mysql(df_raw, "raw_sec_companies")


def run_alpha_vantage_market_status():
    df_market = extract_market_status()
    load_to_mysql(df_market, "raw_alpha_market_status")


def run_alpha_vantage_news_sentiment():
    df_news = extract_news_sentiment()
    load_to_mysql(df_news, "raw_alpha_news_sentiment")


def run_polygon_ohlc():
    df_ohlc = extract_polygon_ohlc()
    load_to_mysql(df_ohlc, "raw_polygon_ohlc")


if __name__ == "__main__":
    run_sec_companies_pipeline()
    run_alpha_vantage_market_status()
    run_alpha_vantage_news_sentiment()
    run_polygon_ohlc()
