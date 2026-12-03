"""Data Access Layer — работа с базой активов и оборудования."""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "database" / "assets.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS assets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT,
                cost REAL,
                status TEXT DEFAULT 'в эксплуатации'
            )
        """)
        # Демо-данные
        if conn.execute("SELECT COUNT(*) FROM assets").fetchone()[0] == 0:
            conn.executemany(
                "INSERT INTO assets (name, category, cost, status) VALUES (?, ?, ?, ?)",
                [
                    ("Ноутбук Dell Latitude", "Оргтехника", 75000, "в эксплуатации"),
                    ("Сервер HP ProLiant", "Серверное оборудование", 320000, "в эксплуатации"),
                    ("Принтер HP LaserJet", "Оргтехника", 18500, "на складе"),
                    ("Монитор Samsung 27\"", "Оргтехника", 22000, "в эксплуатации"),
                ],
            )
            conn.commit()


def get_all_assets():
    with get_connection() as conn:
        return [dict(row) for row in conn.execute("SELECT * FROM assets ORDER BY id").fetchall()]
