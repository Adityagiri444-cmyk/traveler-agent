"""verification aur trust score."""
import os
import sqlite3
import tempfile

from diary import change_trust, read_unverified, set_status, write_log


def check_sqlite_one_file():
    # database file banao aur dekho ki ek hi file bani ya nahi
    with tempfile.TemporaryDirectory() as folder:
        db = sqlite3.connect(os.path.join(folder, "test.db"))
        with db:
            db.execute("CREATE TABLE t (x)")
        db.close()
        return os.listdir(folder) == ["test.db"]


def check_tuples_changeable():
    item = (1, 2)
    try:
        item[0] = 9
    except TypeError:
        return False
    return True


# Ye tests insaan likhta hai. Agent ka message kabhi code ki tarah nahi chalta.
CHECKS = {
    "SQLite stores a whole database in one file.": check_sqlite_one_file,
    "Python tuples can be changed after creation.": check_tuples_changeable,
}


def verify_lessons():
    for lesson_id, baat, agent in read_unverified():
        check = CHECKS.get(baat)
        if check is None:
            continue  # koi test nahi, to "heard only" hi rahega
        if check():
            set_status(lesson_id, "verified")
            score = change_trust(agent, 10)
            write_log("verified", f"{agent} sahi tha, trust {score}")
        else:
            set_status(lesson_id, "wrong")
            score = change_trust(agent, -20)
            write_log("wrong", f"{agent} galat tha, trust {score}")