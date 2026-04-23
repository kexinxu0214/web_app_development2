import sqlite3
import os

DATABASE = 'instance/database.db'

def get_db_connection():
    """建立並傳回資料庫連線"""
    try:
        # 確保 instance 資料夾存在
        if not os.path.exists('instance'):
            os.makedirs('instance')
        
        conn = sqlite3.connect(DATABASE)
        conn.row_factory = sqlite3.Row  # 讓查詢結果可以用欄位名稱取值
        return conn
    except sqlite3.Error as e:
        print(f"資料庫連線錯誤: {e}")
        return None

class BaseModel:
    @staticmethod
    def execute_query(query, params=(), commit=False):
        """執行 SQL 查詢並處理連線與錯誤"""
        conn = get_db_connection()
        if conn is None:
            return None
            
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            
            result = None
            if commit:
                conn.commit()
                result = cursor.lastrowid
            else:
                result = cursor.fetchall()
            
            return result
        except sqlite3.Error as e:
            print(f"SQL 執行錯誤: {e}")
            if commit:
                conn.rollback()
            return None
        finally:
            conn.close()
