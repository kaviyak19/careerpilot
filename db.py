import sqlite3

DB_NAME = "careerpilot.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            date_applied TEXT,
            status TEXT DEFAULT 'Applied',
            notes TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_application(company, role, date_applied, status, notes):
    conn = get_connection()
    conn.execute(
        "INSERT INTO applications (company, role, date_applied, status, notes) VALUES (?, ?, ?, ?, ?)",
        (company, role, date_applied, status, notes),
    )
    conn.commit()
    conn.close()

def get_applications():
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, company, role, date_applied, status, notes FROM applications ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return rows