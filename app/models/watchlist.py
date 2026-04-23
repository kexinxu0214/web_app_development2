from app.models.base import BaseModel

class Watchlist(BaseModel):
    @classmethod
    def add(cls, user_id, drama_id):
        """將劇集加入收藏清單"""
        query = "INSERT OR IGNORE INTO watchlist (user_id, drama_id) VALUES (?, ?)"
        return cls.execute_query(query, (user_id, drama_id), commit=True)

    @classmethod
    def remove(cls, user_id, drama_id):
        """將劇集從收藏清單移除"""
        query = "DELETE FROM watchlist WHERE user_id = ? AND drama_id = ?"
        return cls.execute_query(query, (user_id, drama_id), commit=True)

    @classmethod
    def get_by_user(cls, user_id):
        """取得使用者的所有收藏劇集資料"""
        query = """
            SELECT d.* 
            FROM watchlist w
            JOIN dramas d ON w.drama_id = d.id
            WHERE w.user_id = ?
            ORDER BY w.created_at DESC
        """
        return cls.execute_query(query, (user_id,))

    @classmethod
    def is_in_watchlist(cls, user_id, drama_id):
        """檢查劇集是否已在該使用者的收藏清單中"""
        query = "SELECT 1 FROM watchlist WHERE user_id = ? AND drama_id = ?"
        results = cls.execute_query(query, (user_id, drama_id))
        return len(results) > 0
