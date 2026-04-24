import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "standup.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.execute("PRAGMA journal_mode=WAL")
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS shell_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            command TEXT NOT NULL,
            timestamp TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS file_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filepath TEXT NOT NULL,
            event_type TEXT NOT NULL,
            timestamp TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS git_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            repo TEXT NOT NULL,
            event_type TEXT NOT NULL,
            detail TEXT,
            timestamp TEXT NOT NULL
        );
    """)
    conn.commit()
    conn.close()
    print("[DB] Database ready!")

def insert_shell_event(command):
    conn = get_connection()
    conn.execute("INSERT INTO shell_events (command, timestamp) VALUES (?, ?)",
                 (command, datetime.now().isoformat()))
    conn.commit()
    conn.close()

def insert_file_event(filepath, event_type):
    conn = get_connection()
    conn.execute("INSERT INTO file_events (filepath, event_type, timestamp) VALUES (?, ?, ?)",
                 (filepath, event_type, datetime.now().isoformat()))
    conn.commit()
    conn.close()

def insert_git_event(repo, event_type, detail=""):
    conn = get_connection()
    conn.execute("INSERT INTO git_events (repo, event_type, detail, timestamp) VALUES (?, ?, ?, ?)",
                 (repo, event_type, detail, datetime.now().isoformat()))
    conn.commit()
    conn.close()

def fetch_todays_events():
    conn = get_connection()
    today = datetime.now().strftime("%Y-%m-%d")
    shell = conn.execute("SELECT command, timestamp FROM shell_events WHERE timestamp LIKE ? ORDER BY timestamp",
                         (f"{today}%",)).fetchall()
    files = conn.execute("SELECT filepath, event_type, timestamp FROM file_events WHERE timestamp LIKE ? ORDER BY timestamp",
                         (f"{today}%",)).fetchall()
    git = conn.execute("SELECT repo, event_type, detail, timestamp FROM git_events WHERE timestamp LIKE ? ORDER BY timestamp",
                       (f"{today}%",)).fetchall()
    conn.close()
    return {"shell": shell, "files": files, "git": git}

if __name__ == "__main__":
    init_db()