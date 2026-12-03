
import sqlite3


SCHEMA = """
DROP TABLE IF EXISTS bookings;
DROP TABLE IF EXISTS rooms;

CREATE TABLE rooms (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    capacity INTEGER NOT NULL,
    floor INTEGER NOT NULL
);

CREATE TABLE bookings (
    id INTEGER PRIMARY KEY,
    room TEXT NOT NULL,
    date TEXT NOT NULL,
    time_from TEXT NOT NULL,
    time_to TEXT NOT NULL,
    who TEXT NOT NULL,
    email TEXT NOT NULL
);
"""


SEED_ROOMS = [
    ("Шир", 6, 2),
    ("Изенгард", 6, 3),
    ("Ривенделл", 10, 3),
    ("Мордор", 18, 3),
    ("Рохан", 5, 3),
]


SEED_BOOKINGS = []


def init_db(connection):
    """
    Создает чистую тестовую базу. Используется перед eval.
    """

    connection.executescript(SCHEMA)

    connection.executemany(
        """
        INSERT INTO rooms
        (name, capacity, floor)
        VALUES (?, ?, ?)
        """,
        SEED_ROOMS,
    )

    connection.commit()


def create_connection():
    """
    Создает SQLite-соединение.
    """

    conn = sqlite3.connect(
        "meeting_rooms.db"
    )

    conn.row_factory = sqlite3.Row

    return conn
