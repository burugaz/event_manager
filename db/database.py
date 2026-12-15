import sqlite3
from pathlib import Path
from contextlib import closing

ROOT = Path(__file__).resolve().parents[1]


def connect():
    db = sqlite3.connect(
        ROOT / "data/events.sqlite", detect_types=sqlite3.PARSE_DECLTYPES
    )
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    return db


def rows(sql, *args):
    with closing(connect()) as db:
        return db.execute(sql, args).fetchall()
