import sqlite3

DB_NAME = "careerpilot.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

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
    conn.execute("""
        CREATE TABLE IF NOT EXISTS rounds (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            application_id INTEGER NOT NULL,
            round_name TEXT NOT NULL,
            round_date TEXT,
            result TEXT DEFAULT 'Pending',
            notes TEXT,
            FOREIGN KEY (application_id) REFERENCES applications(id) ON DELETE CASCADE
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

def update_application(app_id, company, role, date_applied, status, notes):
    conn = get_connection()
    conn.execute(
        "UPDATE applications SET company=?, role=?, date_applied=?, status=?, notes=? WHERE id=?",
        (company, role, date_applied, status, notes, app_id),
    )
    conn.commit()
    conn.close()

def delete_application(app_id):
    conn = get_connection()
    conn.execute("DELETE FROM applications WHERE id=?", (app_id,))
    conn.commit()
    conn.close()

def add_round(application_id, round_name, round_date, result, notes):
    conn = get_connection()
    conn.execute(
        "INSERT INTO rounds (application_id, round_name, round_date, result, notes) VALUES (?, ?, ?, ?, ?)",
        (application_id, round_name, round_date, result, notes),
    )
    conn.commit()
    conn.close()

def get_rounds(application_id):
    conn = get_connection()
    rows = conn.execute(
        "SELECT round_name, round_date, result, notes FROM rounds WHERE application_id=? ORDER BY id",
        (application_id,),
    ).fetchall()
    conn.close()
    return rows


def get_status_counts():
    conn = get_connection()
    rows = conn.execute(
        "SELECT status, COUNT(*) FROM applications GROUP BY status"
    ).fetchall()
    conn.close()
    return dict(rows)

def get_round_counts():
    conn = get_connection()
    rows = conn.execute(
        "SELECT result, COUNT(*) FROM rounds GROUP BY result"
    ).fetchall()
    conn.close()
    return dict(rows)