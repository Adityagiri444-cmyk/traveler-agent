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


def setup_safety_tables(db):
    db.execute("CREATE TABLE IF NOT EXISTS blocked (agent TEXT PRIMARY KEY)")
    db.execute("CREATE TABLE IF NOT EXISTS log (kab TEXT, action TEXT, reason TEXT)")


def block_agent(agent):
    db = connect()
    with db:
        setup_safety_tables(db)
        db.execute("INSERT OR IGNORE INTO blocked (agent) VALUES (?)", (agent,))
    db.close()


def is_blocked(agent):
    db = connect()
    with db:
        setup_safety_tables(db)
    row = db.execute("SELECT 1 FROM blocked WHERE agent = ?", (agent,)).fetchone()
    db.close()
    return row is not None


def write_log(action, reason):
    db = connect()
    with db:
        setup_safety_tables(db)
        db.execute(
            "INSERT INTO log VALUES (?, ?, ?)",
            (datetime.now().isoformat(timespec="seconds"), action, reason),
        )
    db.close()
    print(f"{action}: {reason}")
