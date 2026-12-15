import json
from contextlib import closing

from .database import ROOT, connect


def load(name):
    return json.loads((ROOT / "data" / f"{name}.json").read_text(encoding="utf8"))


def main():
    with closing(connect()) as db, db:
        db.executescript((ROOT / "sql/schema.sql").read_text())
        for e in load("events"):
            db.execute(
                "INSERT INTO events VALUES (:id,:title,:date,:capacity) ON CONFLICT(id) DO NOTHING",
                e,
            )
        for r in load("registrations"):
            db.execute(
                "INSERT INTO employees(name) VALUES (?) ON CONFLICT(name) DO NOTHING",
                (r["employee"],),
            )
            db.execute(
                "INSERT INTO registrations SELECT :id,:event_id,id,:is_cancelled "
                "FROM employees WHERE name=:employee ON CONFLICT(id) DO NOTHING",
                r,
            )
        for table in ("events", "employees", "registrations"):
            print(table, db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0])
        if db.execute("PRAGMA foreign_key_check").fetchall():
            raise ValueError("Нарушена связь таблиц")


if __name__ == "__main__":
    main()
