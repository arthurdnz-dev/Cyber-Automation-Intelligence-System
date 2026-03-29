import sqlite3
from datetime import datetime

DB_NAME = "cyber_data.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS analysis (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        url TEXT,
        risk_score INTEGER,
        risk_level TEXT,
        findings TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_analysis(data: dict):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO analysis (url, risk_score, risk_level, findings, created_at)
    VALUES (?, ?, ?, ?, ?)
    """, (
        data.get("url"),
        data.get("risk_score"),
        data.get("risk_level"),
        ", ".join(data.get("findings", [])),
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


def get_all_analysis():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM analysis ORDER BY created_at DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows