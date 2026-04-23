from flask import Blueprint, render_template, request, redirect, url_for, session

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET'])
def login_page():
    """顯示登入頁面"""
    pass

@auth_bp.route('/login', methods=['POST'])
def login():
    """執行登入邏輯"""
    pass

@auth_bp.route('/register', methods=['GET'])
def register_page():
    """顯示註冊頁面"""
    pass

@auth_bp.route('/register', methods=['POST'])
def register():
    """執行註冊邏輯"""
    pass

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """執行登出邏輯"""
    pass
