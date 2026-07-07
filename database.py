import sqlite3
from pathlib import Path

DB_DIR = Path("data")
DB_DIR.mkdir(exist_ok=True)

DB_PATH = DB_DIR / "growbot.db"

conn = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS groups (
    chat_id INTEGER PRIMARY KEY,
    group_name TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS players (
    chat_id INTEGER,
    user_id INTEGER,
    username TEXT,
    size INTEGER DEFAULT 0,
    coins INTEGER DEFAULT 0,
    level INTEGER DEFAULT 1,
    wins INTEGER DEFAULT 0,
    losses INTEGER DEFAULT 0,
    last_grow TEXT,
    next_grow TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (chat_id, user_id)
)
""")

conn.commit()


def get_player(chat_id: int, user_id: int, username: str):
    cursor.execute(
        "SELECT * FROM players WHERE chat_id=? AND user_id=?",
        (chat_id, user_id),
    )
    player = cursor.fetchone()

    if player is None:
        cursor.execute(
            """
            INSERT INTO players (chat_id, user_id, username)
            VALUES (?, ?, ?)
            """,
            (chat_id, user_id, username),
        )
        conn.commit()

        cursor.execute(
            "SELECT * FROM players WHERE chat_id=? AND user_id=?",
            (chat_id, user_id),
        )
        player = cursor.fetchone()

    return player


def register_group(chat_id: int, group_name: str):
    cursor.execute(
        "INSERT OR IGNORE INTO groups(chat_id, group_name) VALUES (?, ?)",
        (chat_id, group_name),
    )
    conn.commit()
