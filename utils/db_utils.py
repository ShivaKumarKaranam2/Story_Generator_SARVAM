import sqlite3
import os

# Path to database
DB_PATH = "outputs/story_app.db"

# Ensure outputs folder exists
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

def get_connection():
    """Return a SQLite connection."""
    conn = sqlite3.connect(DB_PATH)
    return conn

def init_db():
    """Initialize database with users and stories tables."""
    conn = get_connection()
    c = conn.cursor()
    
    # Users table (optional: for authentication)
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            hashed_password TEXT
        )
    """)
    
    # Stories table
    c.execute("""
        CREATE TABLE IF NOT EXISTS stories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            genre TEXT,
            style TEXT,
            story_text TEXT,
            audio_path TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()
    print(f"Database initialized at {DB_PATH}")

# Functions to save and retrieve stories

def save_story(username, genre, style, story_text, audio_path):
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        INSERT INTO stories (username, genre, style, story_text, audio_path)
        VALUES (?, ?, ?, ?, ?)
    """, (username, genre, style, story_text, audio_path))
    conn.commit()
    conn.close()

def get_story_history(username):
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        SELECT id, genre, style, story_text, audio_path, created_at
        FROM stories
        WHERE username = ?
        ORDER BY created_at DESC
    """, (username,))
    rows = c.fetchall()
    conn.close()
    return rows

# Initialize database immediately if this file is run directly
if __name__ == "__main__":
    init_db()
