from sqlalchemy import create_engine
import pandas as pd
from config.config import MYSQL_USER, MYSQL_PASS, MYSQL_HOST, MYSQL_DB

def load_to_mysql(df, table_name):
    engine = create_engine(f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASS}@{MYSQL_HOST}/{MYSQL_DB}")
    df.to_sql(table_name, con=engine, if_exists="append", index=False)
