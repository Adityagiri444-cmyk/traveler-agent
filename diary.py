"""SQLite diary, trust score, block list."""
import sqlite3
from datetime import datetime

DB = "diary.db"


def connect():
    db = sqlite3.connect(DB)
    db.execute("""
        CREATE TABLE IF NOT EXISTS lessons (
            id INTEGER PRIMARY KEY,
            baat TEXT NOT NULL,
            agent TEXT NOT NULL,
            kab TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'heard only',
            archived INTEGER NOT NULL DEFAULT 0
        )
    """)
    return db


def save_lesson(baat, agent):
    db = connect()
    with db:
        db.execute(
            "INSERT INTO lessons (baat, agent, kab) VALUES (?, ?, ?)",
            (baat, agent, datetime.now().isoformat(timespec="seconds")),
        )
    db.close()


def read_lessons():
    db = connect()
    rows = db.execute(
        "SELECT baat, agent, kab, status FROM lessons WHERE archived = 0"
    ).fetchall()
    db.close()
    return rows


if __name__ == "__main__":
    save_lesson("SQLite ek file mein database rakhta hai", "test-agent")
    for row in read_lessons():
        print(row)