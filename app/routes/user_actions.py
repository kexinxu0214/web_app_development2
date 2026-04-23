from flask import Blueprint, request, redirect, url_for, session

user_bp = Blueprint('user', __name__)

@user_bp.route('/drama/<int:drama_id>/rate', methods=['POST'])
def rate_drama(drama_id):
    """提交劇集評分與評論"""
    pass

@user_bp.route('/watchlist')
def watchlist():
    """查看個人收藏清單"""
    pass

@user_bp.route('/watchlist/add/<int:drama_id>', methods=['POST'])
def add_to_watchlist(drama_id):
    """將劇集加入收藏"""
    pass

@user_bp.route('/watchlist/remove/<int:drama_id>', methods=['POST'])
def remove_from_watchlist(drama_id):
    """將劇集從收藏移除"""
    pass
