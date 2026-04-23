from app.models.base import BaseModel

class Drama(BaseModel):
    @classmethod
    def create(cls, title, genre, actor, description=None, cover_image=None):
        """新增一筆劇集資料"""
        query = """
            INSERT INTO dramas (title, description, cover_image, genre, actor)
            VALUES (?, ?, ?, ?, ?)
        """
        return cls.execute_query(query, (title, description, cover_image, genre, actor), commit=True)

    @classmethod
    def get_all(cls):
        """取得所有劇集"""
        query = "SELECT * FROM dramas ORDER BY created_at DESC"
        return cls.execute_query(query)

    @classmethod
    def get_by_id(cls, drama_id):
        """根據 ID 取得單筆劇集詳情"""
        query = "SELECT * FROM dramas WHERE id = ?"
        results = cls.execute_query(query, (drama_id,))
        return results[0] if results else None

    @classmethod
    def update(cls, drama_id, title, genre, actor, description=None, cover_image=None):
        """更新劇集資料"""
        query = """
            UPDATE dramas 
            SET title = ?, description = ?, cover_image = ?, genre = ?, actor = ?
            WHERE id = ?
        """
        return cls.execute_query(query, (title, description, cover_image, genre, actor, drama_id), commit=True)

    @classmethod
    def delete(cls, drama_id):
        """刪除劇集資料"""
        query = "DELETE FROM dramas WHERE id = ?"
        return cls.execute_query(query, (drama_id,), commit=True)

    @classmethod
    def search(cls, keyword):
        """搜尋劇名、類型或演員"""
        query = """
            SELECT * FROM dramas 
            WHERE title LIKE ? OR genre LIKE ? OR actor LIKE ?
            ORDER BY created_at DESC
        """
        like_keyword = f"%{keyword}%"
        return cls.execute_query(query, (like_keyword, like_keyword, like_keyword))

    @classmethod
    def get_by_category(cls, cat_type, name):
        """按分類（演員或類型）篩選劇集"""
        if cat_type == 'actor':
            query = "SELECT * FROM dramas WHERE actor LIKE ? ORDER BY created_at DESC"
        else:
            query = "SELECT * FROM dramas WHERE genre LIKE ? ORDER BY created_at DESC"
        
        return cls.execute_query(query, (f"%{name}%",))
