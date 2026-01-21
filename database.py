import sqlite3
import os

class DatabaseManager:
    def __init__(self, db_name="library.db"):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
        self.initialize_db()

    def connect(self):
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()

    def disconnect(self):
        if self.conn:
            self.conn.commit()
            self.conn.close()

    def initialize_db(self):
        self.connect()
        # Create Books Table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                isbn TEXT UNIQUE,
                is_issued BOOLEAN DEFAULT 0,
                issued_to INTEGER DEFAULT NULL,
                FOREIGN KEY(issued_to) REFERENCES users(id)
            )
        ''')
        # Create Users Table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE
            )
        ''')
        self.disconnect()

    def execute_query(self, query, params=()):
        self.connect()
        try:
            self.cursor.execute(query, params)
            self.conn.commit()
            return self.cursor
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return None
        finally:
            # We don't close here if we want to fetch results,
            # but for simple updates/inserts it's safer.
            # ideally we'd use a context manager.
            pass

    def fetch_all(self, query, params=()):
        self.connect()
        self.cursor.execute(query, params)
        results = self.cursor.fetchall()
        self.disconnect()
        return results

    def fetch_one(self, query, params=()):
        self.connect()
        self.cursor.execute(query, params)
        result = self.cursor.fetchone()
        self.disconnect()
        return result
