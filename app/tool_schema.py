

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
                "required": list(params)
            }
        }
    }



FIND_FREE = {
    "type": "function",
    "function": {
        "name": "find_free_rooms",
        "description": (
            "Найти свободные переговорки. "
            "Используй перед любой бронью. "
            "Учитывает дату, время и количество участников."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "date": {
                    "type": "string"
                },
                "time_from": {
                    "type": "string"
                },
                "time_to": {
                    "type": "string"
                },
                "participants": {
                    "type": "string"
                }
            },
            "required": [
                "date",
                "time_from",
                "time_to",
                "participants"
            ]
        }
    }
}



FIND_BOOKING = {
    "type": "function",
    "function": {
        "name": "find_booking",
        "description": (
            "Найти существующую бронь "
            "по имени, email или дате. "
            "Возвращает id брони для отмены."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "who": {
                    "type": "string"
                },
                "email": {
                    "type": "string"
                },
                "date": {
                    "type": "string"
                }
            },
            "required": [
                "date"
            ]
        }
    }
}



TOOLS = [

    FIND_FREE,

    FIND_BOOKING,


    tool(
        "list_rooms",
        "Список переговорок с названием, вместимостью и этажом"
    ),


    tool(
        "book_room",
        (
            "Создать бронь. "
            "Поля: room, date, time_from, time_to, "
            "participants, who, email. "
            "Использовать только после проверки find_free_rooms."
        ),
        "room",
        "date",
        "time_from",
        "time_to",
        "participants",
        "who",
        "email"
    ),


    tool(
        "cancel_booking",
        (
            "Отменить бронь по id. "
            "Вызывать только после явного подтверждения пользователя."
        ),
        "booking_id"
    ),


    tool(
        "list_bookings",
        (
            "Показать все брони на дату. "
            "Возвращает id, переговорку, время, имя и email."
        ),
        "date"
    ),
]
