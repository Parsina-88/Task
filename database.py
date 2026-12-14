import sqlite3

def connect_db():
    conn = sqlite3.connect("tasks.db")
    return conn


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            due_date TEXT,
            completed INTEGER DEFAULT 0,
            created_at TEXT
        )
    """)

    # Add created_at column to existing databases if missing
    cursor.execute("PRAGMA table_info(tasks)")
    columns = [column[1] for column in cursor.fetchall()]

    if "created_at" not in columns:
        cursor.execute("ALTER TABLE tasks ADD COLUMN created_at TEXT")

    conn.commit()
    conn.close()


create_table()