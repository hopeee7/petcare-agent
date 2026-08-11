import sqlite3
from config import DB_PATH
import os

class PetMemoryManager:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._init_db()

    def _init_db(self):
        """初始化数据库表"""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS pet_profile (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                owner_name TEXT,
                pet_name TEXT,
                species TEXT,
                age INTEGER,
                weight_kg REAL,
                medical_history TEXT
            )
        ''')
        self.conn.commit()

    def update_pet_profile(self, owner: str, name: str, species: str, age: int, weight: float, history: str):
        """更新或插入宠物档案"""
        self.cursor.execute("SELECT id FROM pet_profile WHERE pet_name = ?", (name,))
        record = self.cursor.fetchone()
        
        if record:
            self.cursor.execute('''
                UPDATE pet_profile 
                SET owner_name=?, species=?, age=?, weight_kg=?, medical_history=?
                WHERE pet_name=?
            ''', (owner, species, age, weight, history, name))
        else:
            self.cursor.execute('''
                INSERT INTO pet_profile (owner_name, pet_name, species, age, weight_kg, medical_history)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (owner, name, species, age, weight, history))
        self.conn.commit()

    def get_pet_profile(self, name: str):
        """获取宠物档案给Agent作为上下文"""
        self.cursor.execute("SELECT * FROM pet_profile WHERE pet_name = ?", (name,))
        row = self.cursor.fetchone()
        if row:
            return {
                "owner_name": row[1],
                "pet_name": row[2],
                "species": row[3],
                "age": row[4],
                "weight_kg": row[5],
                "medical_history": row[6]
            }
        return None