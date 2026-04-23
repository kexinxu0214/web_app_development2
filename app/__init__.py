from flask import Flask
import os
import sqlite3
from app.routes.auth import auth_bp
from app.routes.drama import drama_bp
from app.routes.user_actions import user_bp

def create_app():
    app = Flask(__name__)
    # 確保在 app package 內尋找 templates 和 static
    app.template_folder = os.path.join(os.path.dirname(__file__), 'templates')
    app.static_folder = os.path.join(os.path.dirname(__file__), 'static')
    
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev_key')
    
    # Ensure the instance folder exists
    if not os.path.exists('instance'):
        os.makedirs('instance')

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(drama_bp)
    app.register_blueprint(user_bp)

    return app

def init_db():
    """初始化資料庫並從 schema.sql 建立資料表"""
    # 確保 instance 資料夾存在
    if not os.path.exists('instance'):
        os.makedirs('instance')
        
    conn = sqlite3.connect('instance/database.db')
    with open('database/schema.sql', 'r') as f:
        conn.executescript(f.read())
    conn.close()
    print("Database initialized successfully.")
