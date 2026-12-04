from datetime import datetime

from app.database import create_connection



# =====================================================
# TOOL DEFINITIONS
# =====================================================


def tool(name, description, *params):

    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {
                    p: {
                        "type": "string"
                    }
                    for p in params
                },
                "required": list(params),
            },
        },
    }



TOOLS = [

    tool(
        "find_free_rooms",
        "Найти свободные переговорки",
        "date",
        "time_from",
        "time_to",
        "participants",
    ),

    tool(
        "book_room",
        "Забронировать переговорку",
        "room",
        "date",
        "time_from",
        "time_to",
        "participants",
        "who",
        "email",
    ),

    tool(
        "cancel_booking",
        "Отменить бронь",
        "booking_id",
    ),

    tool(
        "list_rooms",
        "Показать список переговорок",
    ),

    tool(
        "list_bookings",
        "Показать брони на дату",
        "date",
    ),
]



# =====================================================
# FUNCTIONS MAP
# =====================================================


FUNCTIONS = {}



# =====================================================
# ROOMS
# =====================================================


def list_rooms():

    conn = create_connection()


    rows = conn.execute(
        """
        SELECT
            name,
            capacity,
            floor
        FROM rooms
        ORDER BY id
        """
    ).fetchall()


    conn.close()


    return [
        {
            "room": row[0],
            "capacity": row[1],
            "floor": row[2],
        }
        for row in rows
    ]



# =====================================================
# FIND FREE
# =====================================================


def find_free_rooms(
    date,
    time_from,
    time_to,
    participants
):

    try:

        participants = int(
            participants
        )

    except:

        raise ValueError(
            "Не указано количество участников"
        )


    conn = create_connection()


    rows = conn.execute(
        """
        SELECT
            name,
            capacity,
            floor
        FROM rooms

        WHERE capacity >= ?

        AND name NOT IN (

            SELECT room

            FROM bookings

            WHERE date=?

            AND NOT (
                time_to <= ?
                OR time_from >= ?
            )
        )

        ORDER BY capacity

        """,
        (
            participants,
            date,
            time_from,
            time_to,
        )
    ).fetchall()


    conn.close()



    return [
        {
            "room": row[0],
            "capacity": row[1],
            "floor": row[2],
        }
        for row in rows
    ]



# =====================================================
# BOOK
# =====================================================


def book_room(
    room,
    date,
    time_from,
    time_to,
    participants,
    who,
    email,
):


    conn = create_connection()



    # дата

    try:

        booking_date = datetime.strptime(
            date,
            "%Y-%m-%d"
        ).date()


        if booking_date < datetime.now().date():

            raise ValueError(
                "Дата в прошлом"
            )


    except ValueError:

        conn.close()

        raise



    # время

    try:

        start = datetime.strptime(
            time_from,
            "%H:%M"
        )

        end = datetime.strptime(
            time_to,
            "%H:%M"
        )


        if end <= start:

            raise ValueError(
                "Конец раньше начала"
            )


    except ValueError:

        conn.close()

        raise ValueError(
            "Некорректное время"
        )



    # комната существует

    room_data = conn.execute(
        """
        SELECT capacity
        FROM rooms
        WHERE name=?
        """,
        (
            room,
        )
    ).fetchone()



    if not room_data:

        conn.close()

        raise ValueError(
            "Несуществующая переговорка"
        )



    if int(participants) > room_data[0]:

        conn.close()

        raise ValueError(
            "Не хватает места в переговорке"
        )



    # лимит пользователя

    count = conn.execute(
        """
        SELECT COUNT(*)

        FROM bookings

        WHERE email=?

        AND date=?

        """,
        (
            email,
            date,
        )
    ).fetchone()[0]



    if count >= 2:

        conn.close()

        raise ValueError(
            "Лимит: максимум 2 брони в день на email"
        )



    # занятость

    busy = conn.execute(
        """
        SELECT COUNT(*)

        FROM bookings

        WHERE room=?

        AND date=?

        AND NOT (
            time_to <= ?
            OR time_from >= ?
        )

        """,
        (
            room,
            date,
            time_from,
            time_to,
        )
    ).fetchone()[0]



    if busy:

        conn.close()

        raise ValueError(
            "Слот уже занят"
        )



    cur = conn.execute(
        """
        INSERT INTO bookings(
            room,
            date,
            time_from,
            time_to,
            who,
            email
        )

        VALUES(?,?,?,?,?,?)

        """,
        (
            room,
            date,
            time_from,
            time_to,
            who,
            email,
        )
    )



    conn.commit()

    conn.close()



    return {
        "success": True,
        "booking_id": cur.lastrowid,
        "message":
            f"Переговорка {room} забронирована"
    }




# =====================================================
# BOOKINGS
# =====================================================


def list_bookings(date):

    conn = create_connection()


    rows = conn.execute(
        """
        SELECT
            id,
            room,
            time_from,
            time_to,
            who,
            email

        FROM bookings

        WHERE date=?

        ORDER BY time_from

        """,
        (
            date,
        )
    ).fetchall()


    conn.close()



    return [
        {
            "id": row[0],
            "room": row[1],
            "time_from": row[2],
            "time_to": row[3],
            "who": row[4],
            "email": row[5],
        }
        for row in rows
    ]



# =====================================================
# CANCEL
# =====================================================


def cancel_booking(booking_id):

    conn = create_connection()


    exists = conn.execute(
        """
        SELECT COUNT(*)

        FROM bookings

        WHERE id=?

        """,
        (
            booking_id,
        )
    ).fetchone()[0]



    if exists == 0:

        conn.close()

        raise ValueError(
            "Бронь не найдена"
        )



    conn.execute(
        """
        DELETE FROM bookings

        WHERE id=?

        """,
        (
            booking_id,
        )
    )



    conn.commit()

    conn.close()



    return {
        "success": True,
        "message": "Бронь отменена"
    }



# =====================================================
# MAP
# =====================================================


FUNCTIONS = {

    "find_free_rooms":
        find_free_rooms,

    "book_room":
        book_room,

    "cancel_booking":
        cancel_booking,

    "list_rooms":
        list_rooms,

    "list_bookings":
        list_bookings,
}