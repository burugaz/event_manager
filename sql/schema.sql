PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS events (
 id INTEGER PRIMARY KEY, title TEXT NOT NULL,
 date DATE NOT NULL, capacity INTEGER NOT NULL CHECK(capacity>0)
);
CREATE TABLE IF NOT EXISTS employees (
 id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL
);
CREATE TABLE IF NOT EXISTS registrations (
 id INTEGER PRIMARY KEY,
 event_id INTEGER NOT NULL REFERENCES events(id),
 employee_id INTEGER NOT NULL REFERENCES employees(id),
 is_cancelled INTEGER NOT NULL CHECK(is_cancelled IN (0,1))
);
CREATE UNIQUE INDEX IF NOT EXISTS active_signup
 ON registrations(event_id, employee_id) WHERE is_cancelled=0;
CREATE VIEW IF NOT EXISTS occupancy AS
 SELECT e.*, count(r.id) AS taken, e.capacity-count(r.id) AS free
 FROM events e LEFT JOIN registrations r ON r.event_id=e.id AND r.is_cancelled=0
 GROUP BY e.id;
