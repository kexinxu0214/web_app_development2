from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app.models.user import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET'])
def register_page():
    """顯示註冊頁面"""
    return render_template('auth/register.html')

@auth_bp.route('/register', methods=['POST'])
def register():
    """執行註冊邏輯"""
    username = request.form.get('username', '').strip()
    email = request.form.get('email', '').strip()
    password = request.form.get('password', '').strip()

    if not username or not email or not password:
        flash("所有欄位均為必填", "danger")
        return redirect(url_for('auth.register_page'))

    # 檢查使用者名稱是否已存在
    if User.get_by_username(username):
        flash("使用者名稱已存在", "danger")
        return redirect(url_for('auth.register_page'))

    # 實務上應使用 werkzeug.security 加密密碼，這裡暫以原始字串示範
    User.create(username, email, password)
    flash("註冊成功，請登入", "success")
    return redirect(url_for('auth.login_page'))

@auth_bp.route('/login', methods=['GET'])
def login_page():
    """顯示登入頁面"""
    return render_template('auth/login.html')

@auth_bp.route('/login', methods=['POST'])
def login():
    """執行登入邏輯"""
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '').strip()

    user = User.get_by_username(username)
    if user and user['password_hash'] == password:  # 密碼比對
        session['user_id'] = user['id']
        session['username'] = user['username']
        flash(f"歡迎回來, {user['username']}!", "success")
        return redirect(url_for('drama.index'))
    
    flash("使用者名稱或密碼錯誤", "danger")
    return redirect(url_for('auth.login_page'))

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """執行登出邏輯"""
    session.clear()
    flash("您已成功登出", "info")
    return redirect(url_for('drama.index'))
