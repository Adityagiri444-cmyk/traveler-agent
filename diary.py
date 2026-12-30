"""SQLite diary, trust score, block list."""

import sqlite3
from datetime import datetime, timedelta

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


def read_unverified():
    db = connect()
    rows = db.execute(
        "SELECT id, baat, agent FROM lessons WHERE status = 'heard only' AND archived = 0"
    ).fetchall()
    db.close()
    return rows


def set_status(lesson_id, status):
    db = connect()
    with db:
        db.execute("UPDATE lessons SET status = ? WHERE id = ?", (status, lesson_id))
    db.close()


def change_trust(agent, amount):
    db = connect()
    with db:
        db.execute(
            "CREATE TABLE IF NOT EXISTS agents (naam TEXT PRIMARY KEY, trust INTEGER NOT NULL)"
        )
        # naya agent 50 se shuru hota hai; score 0 aur 100 ke beech rehta hai
        db.execute("INSERT OR IGNORE INTO agents VALUES (?, 50)", (agent,))
        db.execute(
            "UPDATE agents SET trust = MAX(0, MIN(100, trust + ?)) WHERE naam = ?",
            (amount, agent),
        )
    score = db.execute("SELECT trust FROM agents WHERE naam = ?", (agent,)).fetchone()[
        0
    ]
    db.close()
    return score


def forget_notes(max_days=30):
    db = connect()
    cutoff = (datetime.now() - timedelta(days=max_days)).isoformat(timespec="seconds")
    seen = set()
    duplicates = old = 0
    with db:
        # jaanche hue notes pehle aate hain, taaki duplicate mein wahi bache
        rows = db.execute(
            "SELECT id, baat, kab, status FROM lessons WHERE archived = 0 "
            "ORDER BY status = 'heard only', id"
        ).fetchall()
        for lesson_id, baat, kab, status in rows:
            key = " ".join(baat.lower().split()).rstrip(".!")
            if key in seen:
                duplicates += 1
            elif status == "heard only" and kab < cutoff:
                old += 1
            else:
                seen.add(key)
                continue
            # mitaana nahi, sirf archive karna
            db.execute("UPDATE lessons SET archived = 1 WHERE id = ?", (lesson_id,))
    db.close()
    return duplicates, old
