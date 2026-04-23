from app.models.base import BaseModel

class User(BaseModel):
    @classmethod
    def create(cls, username, email, password_hash):
        """建立新使用者"""
        query = """
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?)
        """
        return cls.execute_query(query, (username, email, password_hash), commit=True)

    @classmethod
    def get_by_username(cls, username):
        """根據使用者名稱取得資料"""
        query = "SELECT * FROM users WHERE username = ?"
        results = cls.execute_query(query, (username,))
        return results[0] if results else None

    @classmethod
    def get_by_id(cls, user_id):
        """根據 ID 取得使用者資料"""
        query = "SELECT * FROM users WHERE id = ?"
        results = cls.execute_query(query, (user_id,))
        return results[0] if results else None

    @classmethod
    def update(cls, user_id, email=None, password_hash=None):
        """更新使用者資料"""
        if not email and not password_hash:
            return None
        
        fields = []
        params = []
        if email:
            fields.append("email = ?")
            params.append(email)
        if password_hash:
            fields.append("password_hash = ?")
            params.append(password_hash)
            
        params.append(user_id)
        query = f"UPDATE users SET {', '.join(fields)} WHERE id = ?"
        return cls.execute_query(query, tuple(params), commit=True)

    @classmethod
    def delete(cls, user_id):
        """刪除使用者"""
        query = "DELETE FROM users WHERE id = ?"
        return cls.execute_query(query, (user_id,), commit=True)
