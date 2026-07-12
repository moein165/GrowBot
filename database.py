import sqlite3
import datetime
import os

# دیتابیس توی همون پوشه‌ی اصلی باشه، نه توی data/
DB_NAME = "growbot.db"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            chat_id INTEGER NOT NULL,
            username TEXT,
            first_name TEXT,
            size REAL DEFAULT 0,
            total_grows INTEGER DEFAULT 0,
            last_grow_time TEXT,
            wait_until TEXT,
            luck INTEGER DEFAULT 0,
            UNIQUE(user_id, chat_id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_settings (
            chat_id INTEGER PRIMARY KEY,
            min_grow REAL DEFAULT 4,
            max_grow REAL DEFAULT 25,
            wait_min_hours INTEGER DEFAULT 8,
            wait_max_hours INTEGER DEFAULT 22
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ دیتابیس در همون پوشه ساخته شد (growbot.db)")

def get_user(user_id, chat_id, username=None, first_name=None):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE user_id = ? AND chat_id = ?", (user_id, chat_id))
    user = cursor.fetchone()
    if user:
        conn.close()
        return dict(user)
    
    now = datetime.datetime.now().isoformat()
    cursor.execute('''
        INSERT INTO users (user_id, chat_id, username, first_name, last_grow_time, wait_until, luck)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (user_id, chat_id, username, first_name, now, now, 0))
    conn.commit()
    cursor.execute("SELECT * FROM users WHERE user_id = ? AND chat_id = ?", (user_id, chat_id))
    new_user = cursor.fetchone()
    conn.close()
    return dict(new_user)

def update_user(user_id, chat_id, **kwargs):
    if not kwargs:
        return
    conn = get_db()
    cursor = conn.cursor()
    set_clause = ", ".join([f"{key} = ?" for key in kwargs.keys()])
    values = list(kwargs.values()) + [user_id, chat_id]
    cursor.execute(f"UPDATE users SET {set_clause} WHERE user_id = ? AND chat_id = ?", values)
    conn.commit()
    conn.close()

def get_top_users(chat_id, limit=10):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT user_id, username, first_name, size
        FROM users WHERE chat_id = ?
        ORDER BY size DESC LIMIT ?
    ''', (chat_id, limit))
    users = cursor.fetchall()
    conn.close()
    return [dict(u) for u in users]

def get_chat_settings(chat_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM chat_settings WHERE chat_id = ?", (chat_id,))
    settings = cursor.fetchone()
    if not settings:
        cursor.execute("INSERT INTO chat_settings (chat_id) VALUES (?)", (chat_id,))
        conn.commit()
        cursor.execute("SELECT * FROM chat_settings WHERE chat_id = ?", (chat_id,))
        settings = cursor.fetchone()
    conn.close()
    return dict(settings)

def update_chat_settings(chat_id, **kwargs):
    if not kwargs:
        return
    conn = get_db()
    cursor = conn.cursor()
    set_clause = ", ".join([f"{key} = ?" for key in kwargs.keys()])
    values = list(kwargs.values()) + [chat_id]
    cursor.execute(f"UPDATE chat_settings SET {set_clause} WHERE chat_id = ?", values)
    conn.commit()
    conn.close()
