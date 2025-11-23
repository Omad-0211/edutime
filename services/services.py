import sqlite3
import datetime
from utils.env import config

class Database:
    def __init__(self):
        self.db_name = config.DB_NAME
    
    async def init_db(self):
        """Ma'lumotlar bazasini ishga tushirish"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Users jadvali
        cursor.execute('''CREATE TABLE IF NOT EXISTS users
                         (user_id INTEGER PRIMARY KEY, 
                          full_name TEXT,
                          subscribed INTEGER DEFAULT 0, 
                          voted INTEGER DEFAULT 0, 
                          vote_school INTEGER DEFAULT 0,
                          voted_at TEXT)''')
        
        # Schools jadvali
        cursor.execute('''CREATE TABLE IF NOT EXISTS schools
                         (school_id INTEGER PRIMARY KEY, 
                          name TEXT, 
                          votes INTEGER DEFAULT 0)''')
        
        # Maktablar mavjudligini tekshirish
        cursor.execute("SELECT COUNT(*) FROM schools")
        count = cursor.fetchone()[0]
        
        if count == 0:
            # 60 ta maktab nomlari
            school_names = [
                "1-Sonli Umumiy O'rta Ta'lim Maktabi", "2-Sonli Ixtisoslashtirilgan Maktab",
                # ... (qolgan 58 ta maktab)
                "60-Sonli Termiz Maktab"
            ]
            
            for i, name in enumerate(school_names, 1):
                cursor.execute(
                    "INSERT INTO schools (school_id, name, votes) VALUES (?, ?, ?)",
                    (i, name, 0)
                )
        
        conn.commit()
        conn.close()
    
    async def check_subscription(self, user_id: int) -> bool:
        """Foydalanuvchi kanalga obuna bo'lganmi tekshirish"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute(
            "SELECT subscribed FROM users WHERE user_id = ?", 
            (user_id,)
        )
        result = cursor.fetchone()
        conn.close()
        
        return result and result[0] == 1
    
    async def update_subscription(self, user_id: int, full_name: str):
        """Foydalanuvchini obuna bo'lgan deb belgilash"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute(
            """INSERT OR REPLACE INTO users 
            (user_id, full_name, subscribed, voted, vote_school) 
            VALUES (?, ?, 1, 0, 0)""",
            (user_id, full_name)
        )
        conn.commit()
        conn.close()
    
    async def has_user_voted(self, user_id: int) -> bool:
        """Foydalanuvchi ovoz berganmi tekshirish"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute(
            "SELECT voted FROM users WHERE user_id = ?", 
            (user_id,)
        )
        result = cursor.fetchone()
        conn.close()
        
        return result and result[0] == 1
    
    async def register_vote(self, user_id: int, school_id: int):
        """Ovoz berish - MUHIM: Bu yerda voted=1 qilinadi"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Foydalanuvchini yangilaymiz - voted=1 qilamiz
        cursor.execute(
            """UPDATE users SET voted = 1, vote_school = ?, voted_at = ?
            WHERE user_id = ?""",
            (school_id, datetime.datetime.now().isoformat(), user_id)
        )
        
        # Agar foydalanuvchi mavjud bo'lmasa, yangi yaratish
        if cursor.rowcount == 0:
            cursor.execute(
                """INSERT INTO users 
                (user_id, voted, vote_school, voted_at) 
                VALUES (?, 1, ?, ?)""",
                (user_id, school_id, datetime.datetime.now().isoformat())
            )
        
        # Maktab ovozlarini yangilaymiz
        cursor.execute(
            "UPDATE schools SET votes = votes + 1 WHERE school_id = ?",
            (school_id,)
        )
        
        conn.commit()
        conn.close()
    
    async def get_schools(self, page: int = 0) -> list:
        """Maktablar ro'yxatini olish (sahifalash bilan)"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute(
            "SELECT school_id, name, votes FROM schools ORDER BY school_id LIMIT 20 OFFSET ?",
            (page * 20,)
        )
        schools = cursor.fetchall()
        conn.close()
        
        return schools
    
    async def get_schools_count(self) -> int:
        """Maktablar soni"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM schools")
        result = cursor.fetchone()
        conn.close()
        
        return result[0] if result else 0
    
    async def get_school_by_id(self, school_id: int) -> tuple:
        """Maktab ma'lumotlarini olish"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute(
            "SELECT school_id, name, votes FROM schools WHERE school_id = ?",
            (school_id,)
        )
        school = cursor.fetchone()
        conn.close()
        
        return school
    
    async def get_voting_results(self) -> list:
        """Ovoz berish natijalari"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute(
            "SELECT school_id, name, votes FROM schools ORDER BY votes DESC, school_id ASC"
        )
        results = cursor.fetchall()
        conn.close()
        
        return results
    
    async def get_total_votes(self) -> int:
        """Jami ovozlar soni"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute("SELECT SUM(votes) FROM schools")
        result = cursor.fetchone()
        conn.close()
        
        return result[0] if result[0] else 0
    
    async def get_user_vote(self, user_id: int) -> tuple:
        """Foydalanuvchi qaysi maktabga ovoz bergan"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute(
            "SELECT u.vote_school, s.name FROM users u LEFT JOIN schools s ON u.vote_school = s.school_id WHERE u.user_id = ?",
            (user_id,)
        )
        result = cursor.fetchone()
        conn.close()
        
        return result

db = Database()