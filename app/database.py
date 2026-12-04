import sqlite3
import datetime

from app.config import TODAY, plus_days

db = sqlite3.connect("meeting_rooms.db")
db.row_factory = sqlite3.Row

SCHEMA = """
DROP TABLE IF EXISTS bookings;
DROP TABLE IF EXISTS rooms;
CREATE TABLE rooms (
    id       INTEGER PRIMARY KEY,
    name     TEXT NOT NULL UNIQUE,
    capacity INTEGER NOT NULL,
    floor    INTEGER NOT NULL
);
CREATE TABLE bookings (
    id        INTEGER PRIMARY KEY,
    room      TEXT NOT NULL,
    date      TEXT NOT NULL,
    time_from TEXT NOT NULL,
    time_to   TEXT NOT NULL,
    who       TEXT NOT NULL,
    email     TEXT NOT NULL
);
"""

SEED_ROOMS = [
    ("Шир", 6, 2),
    ("Изенгард", 6, 3),
    ("Ривенделл", 10, 3),
    ("Мордор", 18, 3),
    ("Рохан", 5, 3)
]

SEED_BOOKINGS = [
    # (room, date, time_from, time_to, who, email)
    ("Шир",   plus_days(2), "10:00", "11:00", "Гимли", "gimli@onering.com"),
    ("Рохан",  plus_days(2), "12:00", "13:00", "Арагорн", "aragorn@onering.com"),
    ("Изенгард", plus_days(2), "15:00", "16:30", "Саруман", "saruman@onering.com"),
    ("Мордор", plus_days(3), "11:00", "12:00", "Саурон", "sauron@onering.com"),
    ("Ривенделл", plus_days(3), "14:00", "15:00", "Леголас", "legolas@onering.com"),
    ("Мордор", plus_days(4), "09:00", "13:00", "Фродо", "frodo@onering.com")
]


def init_db():
    """Пересоздает базу с нуля"""
    db.executescript(SCHEMA)
    db.executemany("INSERT INTO rooms (name, capacity, floor) VALUES (?, ?, ?)", SEED_ROOMS)
    db.executemany(
        "INSERT INTO bookings (room, date, time_from, time_to, who, email) VALUES (?, ?, ?, ?, ?, ?)",
        SEED_BOOKINGS,
    )
    db.commit()
