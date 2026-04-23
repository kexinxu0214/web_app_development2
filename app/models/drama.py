from app.models.base import BaseModel

class Drama(BaseModel):
    @classmethod
    def create(cls, title, description, cover_image, genre, actor):
        query = """
            INSERT INTO dramas (title, description, cover_image, genre, actor)
            VALUES (?, ?, ?, ?, ?)
        """
        return cls.execute_query(query, (title, description, cover_image, genre, actor), commit=True)

    @classmethod
    def get_all(cls):
        query = "SELECT * FROM dramas ORDER BY created_at DESC"
        return cls.execute_query(query)

    @classmethod
    def get_by_id(cls, drama_id):
        query = "SELECT * FROM dramas WHERE id = ?"
        results = cls.execute_query(query, (drama_id,))
        return results[0] if results else None

    @classmethod
    def search(cls, keyword):
        query = """
            SELECT * FROM dramas 
            WHERE title LIKE ? OR genre LIKE ? OR actor LIKE ?
            ORDER BY created_at DESC
        """
        like_keyword = f"%{keyword}%"
        return cls.execute_query(query, (like_keyword, like_keyword, like_keyword))

    @classmethod
    def get_by_category(cls, cat_type, name):
        if cat_type == 'actor':
            query = "SELECT * FROM dramas WHERE actor LIKE ? ORDER BY created_at DESC"
        else:
            query = "SELECT * FROM dramas WHERE genre LIKE ? ORDER BY created_at DESC"
        
        return cls.execute_query(query, (f"%{name}%",))
