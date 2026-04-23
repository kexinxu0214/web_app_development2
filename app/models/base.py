import sqlite3
import os

DATABASE = 'instance/database.db'

def get_db_connection():
    # Ensure instance folder exists
    if not os.path.exists('instance'):
        os.makedirs('instance')
    
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Allow accessing columns by name
    return conn

class BaseModel:
    @staticmethod
    def execute_query(query, params=(), commit=False):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query, params)
        
        result = None
        if commit:
            conn.commit()
            result = cursor.lastrowid
        else:
            result = cursor.fetchall()
            
        conn.close()
        return result
