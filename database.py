import sqlite3

def get_db_connection():
    conn = sqlite3.connect("cloudops.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_name TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def insert_sample_data():
    conn = get_db_connection()

    count = conn.execute(
        "SELECT COUNT(*) FROM tasks"
    ).fetchone()[0]

    if count == 0:
        conn.executemany(
            "INSERT INTO tasks (task_name, status) VALUES (?, ?)",
            [
                ("Flask Application", "Completed"),
                ("Database Integration", "In Progress"),
                ("CI/CD Pipeline", "Pending")
            ]
        )

    conn.commit()
    conn.close()
