import sqlite3
import os

DB_NAME = "certificates.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    c = conn.cursor()
    
    # Create Certificates table
    c.execute('''
        CREATE TABLE IF NOT EXISTS certificates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            certificate_id TEXT UNIQUE NOT NULL,
            student_name TEXT NOT NULL,
            course_title TEXT NOT NULL,
            issue_date TEXT NOT NULL,
            duration TEXT NOT NULL,
            skills TEXT,
            authorized_institution TEXT NOT NULL,
            signature_image TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create Users table for Admin
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    
    # Check if admin exists, if not create default
    # Note: In a real app, use hashed passwords (e.g., werkzeug.security.generate_password_hash)
    # For this demo, we'll store simple hash or plain text for simplicity, but I will use a simple hash approach in the app logic.
    # Here we just insert if empty.
    c.execute('SELECT count(*) FROM users')
    if c.fetchone()[0] == 0:
        # Default admin: username=admin, password=admin123 (hashed logic will be in app.py or we insert pre-hashed here)
        # Let's handle seeding in app.py to keep hashing logic centralized
        pass

    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database initialized.")
