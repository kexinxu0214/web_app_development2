from flask import Blueprint, request, redirect, url_for, session, flash, render_template
from app.models.rating import Rating
from app.models.watchlist import Watchlist

user_bp = Blueprint('user', __name__)

def is_logged_in():
    return 'user_id' in session

@user_bp.route('/drama/<int:drama_id>/rate', methods=['POST'])
def rate_drama(drama_id):
    """提交劇集評分與評論"""
    if not is_logged_in():
        flash("請先登入後再進行評分", "warning")
        return redirect(url_for('auth.login_page'))
    
    score = request.form.get('score')
    comment = request.form.get('comment', '').strip()
    
    if not score:
        flash("請選擇評分星級", "danger")
        return redirect(url_for('drama.detail', drama_id=drama_id))
    
    Rating.create(session['user_id'], drama_id, int(score), comment)
    flash("評分提交成功！", "success")
    return redirect(url_for('drama.detail', drama_id=drama_id))

@user_bp.route('/watchlist')
def watchlist():
    """查看個人收藏清單"""
    if not is_logged_in():
        flash("請先登入以查看收藏清單", "warning")
        return redirect(url_for('auth.login_page'))
    
    items = Watchlist.get_by_user(session['user_id'])
    return render_template('user/watchlist.html', dramas=items)

@user_bp.route('/watchlist/add/<int:drama_id>', methods=['POST'])
def add_to_watchlist(drama_id):
    """將劇集加入收藏"""
    if not is_logged_in():
        flash("請先登入後再加入收藏", "warning")
        return redirect(url_for('auth.login_page'))
    
    Watchlist.add(session['user_id'], drama_id)
    flash("已加入收藏夾", "success")
    return redirect(request.referrer or url_for('drama.detail', drama_id=drama_id))

@user_bp.route('/watchlist/remove/<int:drama_id>', methods=['POST'])
def remove_from_watchlist(drama_id):
    """將劇集從收藏移除"""
    if not is_logged_in():
        return redirect(url_for('auth.login_page'))
    
    Watchlist.remove(session['user_id'], drama_id)
    flash("已從收藏夾移除", "info")
    return redirect(url_for('user.watchlist'))
