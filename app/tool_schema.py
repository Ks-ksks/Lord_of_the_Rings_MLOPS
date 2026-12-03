
def tool(name, description, *params):
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {
                    p: {"type": "string"}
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
        "description": "Свободные переговорки на дату и интервал времени (ГГГГ-ММ-ДД, ЧЧ:ММ)",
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
                "time_to"
            ]
        }
    }
}


TOOLS = [
    FIND_FREE,

    tool(
        "list_rooms",
        "Список всех переговорок: название, вместимость, этаж"
    ),

    tool(
        "book_room",
        "Забронировать переговорку: room, дата ГГГГ-ММ-ДД, время ЧЧ:ММ, participants (число участников), who (имя), email. Откажет при нарушении правил: прошлое, пересечение, лимит 2 брони в день, вместимость",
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
        "Отменить бронь по ее id (номера см. в list_bookings)",
        "booking_id"
    ),

    tool(
        "list_bookings",
        "Все брони на дату ГГГГ-ММ-ДД: переговорка, слот, кто забронировал, email для связи",
        "date"
    ),
]
