import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy import create_engine
import pandas as pd
from config.config import MYSQL_CONFIG

def load_to_mysql(df, table_name):
    """
    Load DataFrame vào MySQL database
    
    Args:
        df (pandas.DataFrame): DataFrame cần load
        table_name (str): Tên bảng trong database
    
    Returns:
        bool: True nếu thành công, False nếu thất bại
    """
    try:
        if df is None:
            print(f"Bo qua load: DataFrame None cho bang {table_name}")
            return False
        if isinstance(df, pd.DataFrame) and df.empty:
            print(f"Bo qua load: DataFrame rong cho bang {table_name}")
            return False

        connection_string = f"mysql+pymysql://{MYSQL_CONFIG['user']}:{MYSQL_CONFIG['pass']}@{MYSQL_CONFIG['host']}/{MYSQL_CONFIG['database']}"
        engine = create_engine(connection_string)

        # Log thong tin de debug khi gap loi schema
        print(f"Dang load vao bang: {table_name}; so dong: {len(df)}; so cot: {len(df.columns)}")
        try:
            print("Kieu du lieu:\n", df.dtypes)
            print("Mau 3 dong:\n", df.head(3))
        except Exception:
            pass

        df.to_sql(table_name, engine, if_exists='replace', index=False)
        print(f"Du lieu nap vao thanh cong: {table_name}")
        return True
    except Exception as e:
        print(f"Lỗi khi load dữ liệu vào MySQL ({table_name}): {str(e)}")
        return False

