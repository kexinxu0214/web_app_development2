from app.models.base import BaseModel

class Rating(BaseModel):
    @classmethod
    def create(cls, user_id, drama_id, score, comment):
        """新增評分與評論"""
        query = """
            INSERT INTO ratings (user_id, drama_id, score, comment)
            VALUES (?, ?, ?, ?)
        """
        return cls.execute_query(query, (user_id, drama_id, score, comment), commit=True)

    @classmethod
    def get_by_drama(cls, drama_id):
        """取得特定劇集的所有評分與評論（包含使用者名稱）"""
        query = """
            SELECT r.*, u.username 
            FROM ratings r
            JOIN users u ON r.user_id = u.id
            WHERE r.drama_id = ?
            ORDER BY r.created_at DESC
        """
        return cls.execute_query(query, (drama_id,))

    @classmethod
    def get_average_score(cls, drama_id):
        """計算劇集的平均分數"""
        query = "SELECT AVG(score) as avg_score FROM ratings WHERE drama_id = ?"
        results = cls.execute_query(query, (drama_id,))
        return results[0]['avg_score'] if results and results[0]['avg_score'] else 0

    @classmethod
    def delete(cls, rating_id):
        """刪除評分"""
        query = "DELETE FROM ratings WHERE id = ?"
        return cls.execute_query(query, (rating_id,), commit=True)
