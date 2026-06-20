import sqlite3

conn = sqlite3.connect("game.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    username TEXT PRIMARY KEY,
    score INTEGER,
    level INTEGER
)
""")

conn.commit()

def login_user(username):
    cursor.execute("SELECT * FROM users WHERE username=?", (username,))
    user = cursor.fetchone()

    if user is None:
        cursor.execute("INSERT INTO users VALUES (?, ?, ?)", (username, 0, 1))
        conn.commit()
        return 0, 1
    else:
        return user[1], user[2]

def update_user(username, score, level):
    cursor.execute("UPDATE users SET score=?, level=? WHERE username=?", (score, level, username))
    conn.commit()