import re
import datetime

from app.config import TODAY
from app.database import db


def check_date(date):
    if not re.match(r"\d{4}-\d{2}-\d{2}$", date or ""):
        raise ValueError(f"Неверный формат даты «{date}», нужен ГГГГ-ММ-ДД")
    try:
        datetime.date.fromisoformat(date)
    except ValueError:
        raise ValueError(f"Несуществующая дата «{date}»")


def check_time(time):
    if not re.match(r"\d{2}:\d{2}$", time or ""):
        raise ValueError(f"Неверный формат времени «{time}», нужен ЧЧ:ММ")


def list_rooms():
    return [dict(row) for row in db.execute("SELECT * FROM rooms ORDER BY id")]


def find_free_rooms(date, time_from, time_to, participants=None):
    check_date(date)
    check_time(time_from)
    check_time(time_to)
    participants = int(participants) if participants not in (None, "") else None
    rooms = [dict(r) for r in db.execute("SELECT * FROM rooms")]
    bookings = [dict(r) for r in db.execute("SELECT * FROM bookings WHERE date = ?", (date,))]
    free = []
    for room in rooms:

        busy = any(b["room"] == room["name"] and b["time_from"] < time_to and b["time_to"] > time_from
                   for b in bookings)
        if not busy and (participants is None or room["capacity"] >= participants):
            free.append(room)
    return free


def book_room(room, date, time_from, time_to, participants, who, email):
    participants = int(participants)
    check_date(date)
    check_time(time_from)
    check_time(time_to)
    if time_from >= time_to:
        raise ValueError(f"Начало {time_from} не раньше конца {time_to}")
    if date < TODAY:
        raise ValueError(f"Дата {date} в прошлом: сегодня {TODAY}, бронировать прошедшее нельзя")
    row = db.execute("SELECT * FROM rooms WHERE name = ?", (room,)).fetchone()
    if not row:
        names = [r["name"] for r in db.execute("SELECT name FROM rooms")]
        raise ValueError(f"Переговорки «{room}» нет. Есть: {', '.join(names)}")
    if participants > row["capacity"]:
        raise ValueError(f"Мест в «{room}» всего {row['capacity']}. Количество участников встречи: {participants}. Эта переговорка не подходит.")
    overlap = db.execute(
        "SELECT COUNT(*) FROM bookings WHERE room = ? AND date = ? AND time_from < ? AND time_to > ?",
        (room, date, time_to, time_from),
    ).fetchone()[0]
    if overlap:
        raise ValueError(f"{date} переговорка «{room}» уже занята в пересекающийся слот ({time_from}–{time_to})")
    same_day = db.execute(
        "SELECT COUNT(*) FROM bookings WHERE email = ? AND date = ?",
        (email, date),
    ).fetchone()[0]
    if same_day >= 2:
        raise ValueError(f"Максимум 2 брони в день. Броней на {date} у {who}: {same_day}.")
    db.execute(
        "INSERT INTO bookings (room, date, time_from, time_to, who, email) VALUES (?, ?, ?, ?, ?, ?)",
        (room, date, time_from, time_to, who, email),
    )
    db.commit()
    return {"status": "ok", "details": f"«{room}» {date} {time_from}–{time_to} для {who} ({email})"}


def cancel_booking(booking_id):
    try:
        booking_id = int(booking_id)
    except (TypeError, ValueError):
        raise ValueError(f"Номер брони должен быть числом, получено: {booking_id!r}")
    row = db.execute("SELECT * FROM bookings WHERE id = ?", (booking_id,)).fetchone()
    if not row:
        raise ValueError(f"Брони с номером {booking_id} нет. С номерами можно ознакомиться в list_bookings")
    db.execute("DELETE FROM bookings WHERE id = ?", (booking_id,))
    db.commit()
    return {"status": "cancelled", "cancelled": dict(row)}


def list_bookings(date):
    check_date(date)
    return [dict(row) for row in db.execute(
        "SELECT * FROM bookings WHERE date = ? ORDER BY time_from", (date,))]


FUNCTIONS = {
    "list_rooms": list_rooms,
    "find_free_rooms": find_free_rooms,
    "book_room": book_room,
    "cancel_booking": cancel_booking,
    "list_bookings": list_bookings,
}
