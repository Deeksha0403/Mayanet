
import sqlite3
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Database location
DATABASE_PATH = BASE_DIR / "data" / "mayanet.db"


def get_connection():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_ip TEXT NOT NULL,
            event_type TEXT NOT NULL,
            description TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def insert_event(source_ip, event_type, description):
    connection = get_connection()

    cursor = connection.execute("""
        INSERT INTO events (source_ip, event_type, description)
        VALUES (?, ?, ?)
    """, (source_ip, event_type, description))

    event_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return event_id


def get_all_events():
    connection = get_connection()

    rows = connection.execute("""
        SELECT * FROM events
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return [dict(row) for row in rows]
