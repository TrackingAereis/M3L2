import sqlite3
from config import database

class DB_Manager:
    def __init__(self, database):
        self.database = database # Nama databasenya
        
    def create_tables(self):
        koneksi = sqlite3.connect(self.database)
        with koneksi:
            koneksi.execute("""
            CREATE TABLE projects (
    project_id INTEGER PRIMARY KEY,
    user_id INTEGER,
    project_name TEXT NOT NULL,
    description TEXT,
    url TEXT,
    status_id INTEGER,
    FOREIGN KEY(status_id) REFERENCES status(status_id))
""")
            koneksi.commit()

if __name__ == '__main__':
    manager = DB_Manager(database)
    manager.create_tables()