from flask import Blueprint, render_template, request, flash
from app.models.drama import Drama
from app.models.rating import Rating

drama_bp = Blueprint('drama', __name__)

@drama_bp.route('/')
def index():
    """首頁：顯示推薦與熱門劇集"""
    dramas = Drama.get_all()
    # 這裡可以進一步篩選熱門劇集，目前先顯示全部
    return render_template('index.html', dramas=dramas)

@drama_bp.route('/search')
def search():
    """搜尋劇集"""
    keyword = request.args.get('q', '').strip()
    if not keyword:
        flash("請輸入關鍵字進行搜尋", "warning")
        return render_template('drama/list.html', dramas=[], keyword="")
    
    dramas = Drama.search(keyword)
    return render_template('drama/list.html', dramas=dramas, keyword=keyword)

@drama_bp.route('/category/actor/<name>')
def actor_category(name):
    """按演員分類瀏覽"""
    dramas = Drama.get_by_category('actor', name)
    return render_template('drama/list.html', dramas=dramas, title=f"演員: {name}")

@drama_bp.route('/category/genre/<name>')
def genre_category(name):
    """按類型分類瀏覽"""
    dramas = Drama.get_by_category('genre', name)
    return render_template('drama/list.html', dramas=dramas, title=f"類型: {name}")

@drama_bp.route('/drama/<int:drama_id>')
def detail(drama_id):
    """劇集詳情頁面"""
    drama = Drama.get_by_id(drama_id)
    if not drama:
        flash("找不到該劇集資料", "danger")
        return render_template('404.html'), 404
    
    ratings = Rating.get_by_drama(drama_id)
    avg_score = Rating.get_average_score(drama_id)
    
    return render_template('drama/detail.html', 
                           drama=drama, 
                           ratings=ratings, 
                           avg_score=round(avg_score, 1))
