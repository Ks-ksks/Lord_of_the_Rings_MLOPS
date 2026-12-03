
from datetime import datetime
from app.database import create_connection


def check_date(date):
    """
    Проверяет корректность даты.
    """
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def check_time(time):
    """
    Проверяет формат времени.
    """
    try:
        datetime.strptime(time, "%H:%M")
        return True
    except ValueError:
        return False


def list_rooms():
    """
    Возвращает список переговорок.
    """

    conn = create_connection()

    rooms = conn.execute(
        """
        SELECT *
        FROM rooms
        ORDER BY id
        """
    ).fetchall()

    conn.close()

    return [dict(room) for room in rooms]


def find_free_rooms(
    date,
    time_from,
    time_to,
    participants=None
):
    """
    Ищет свободные переговорки.
    """

    conn = create_connection()

    query = """
    SELECT *
    FROM rooms
    WHERE capacity >= ?
    AND name NOT IN (
        SELECT room
        FROM bookings
        WHERE date = ?
        AND NOT (
            time_to <= ?
            OR time_from >= ?
        )
    )
    """

    rows = conn.execute(
        query,
        (
            participants or 0,
            date,
            time_from,
            time_to
        )
    ).fetchall()

    conn.close()

    return [dict(row) for row in rows]


def book_room(
    room,
    date,
    time_from,
    time_to,
    participants,
    who,
    email
):
    """
    Создает бронь.
    """

    conn = create_connection()

    conn.execute(
        """
        INSERT INTO bookings
        (room, date, time_from, time_to, who, email)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            room,
            date,
            time_from,
            time_to,
            who,
            email
        )
    )

    conn.commit()
    conn.close()

    return {
        "status": "booked",
        "room": room,
        "date": date
    }


def cancel_booking(booking_id):
    """
    Отмена брони.
    """

    conn = create_connection()

    conn.execute(
        """
        DELETE FROM bookings
        WHERE id = ?
        """,
        (booking_id,)
    )

    conn.commit()
    conn.close()

    return {
        "status": "cancelled",
        "id": booking_id
    }


def list_bookings(date):
    """
    Показывает существующие брони.
    """

    conn = create_connection()

    rows = conn.execute(
        """
        SELECT *
        FROM bookings
        WHERE date = ?
        """,
        (date,)
    ).fetchall()

    conn.close()

    return [dict(row) for row in rows]
