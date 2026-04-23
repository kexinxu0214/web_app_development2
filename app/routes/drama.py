from flask import Blueprint, render_template, request

drama_bp = Blueprint('drama', __name__)

@drama_bp.route('/')
def index():
    """首頁：顯示推薦與熱門劇集"""
    pass

@drama_bp.route('/search')
def search():
    """搜尋劇集"""
    pass

@drama_bp.route('/category/actor/<name>')
def actor_category(name):
    """按演員分類瀏覽"""
    pass

@drama_bp.route('/category/genre/<name>')
def genre_category(name):
    """按類型分類瀏覽"""
    pass

@drama_bp.route('/drama/<int:drama_id>')
def detail(drama_id):
    """劇集詳情頁面"""
    pass
