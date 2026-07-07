import sqlite3

conn = sqlite3.connect("data/growbot.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    username TEXT,
    size INTEGER DEFAULT 0,
    coins INTEGER DEFAULT 0,
    level INTEGER DEFAULT 1,
    wins INTEGER DEFAULT 0,
    losses INTEGER DEFAULT 0,
    last_grow TEXT,
    next_grow TEXT
)
""")

conn.commit()


def get_user(user_id, username):
    cursor.execute("SELECT * FROM users WHERE user_id=?", (user_id,))
    user = cursor.fetchone()

    if not user:
        cursor.execute(
            "INSERT INTO users (user_id, username) VALUES (?, ?)",
            (user_id, username)
        )
        conn.commit()

        cursor.execute("SELECT * FROM users WHERE user_id=?", (user_id,))
        user = cursor.fetchone()

    return user


def update_user(user_id, size, last_grow, next_grow):
    cursor.execute(
        "UPDATE users SET size=?, last_grow=?, next_grow=? WHERE user_id=?",
        (size, last_grow, next_grow, user_id)
    )
    conn.commit()
