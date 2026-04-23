from app.models.base import BaseModel

class User(BaseModel):
    @classmethod
    def create(cls, username, email, password_hash):
        query = """
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?)
        """
        return cls.execute_query(query, (username, email, password_hash), commit=True)

    @classmethod
    def get_by_username(cls, username):
        query = "SELECT * FROM users WHERE username = ?"
        results = cls.execute_query(query, (username,))
        return results[0] if results else None

    @classmethod
    def get_by_id(cls, user_id):
        query = "SELECT * FROM users WHERE id = ?"
        results = cls.execute_query(query, (user_id,))
        return results[0] if results else None
