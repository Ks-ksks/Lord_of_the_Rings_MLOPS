
import json
import time
import urllib.request


from app.config import (
    OPENAI_API_KEY,
    MODEL_NAME
)

from app.prompts import SYSTEM_PROMPT_V1

from app.tools import (
    list_rooms,
    find_free_rooms,
    book_room,
    cancel_booking,
    list_bookings
)

from app.tool_schema import TOOLS


FUNCTIONS = {
    "list_rooms": list_rooms,
    "find_free_rooms": find_free_rooms,
    "book_room": book_room,
    "cancel_booking": cancel_booking,
    "list_bookings": list_bookings,
}


BASE_URL = "https://api.openai.com/v1"


def chat(messages, tools=None, **params):
    """
    Запрос к LLM.
    """

    body = {
        "model": MODEL_NAME,
        "messages": messages,
        **params
    }

    if tools:
        body["tools"] = tools


    request = urllib.request.Request(
        f"{BASE_URL}/chat/completions",
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {OPENAI_API_KEY}",
        },
    )


    with urllib.request.urlopen(request) as response:
        return json.load(response)



def run_agent(history, max_steps=5):

    trace = {
        "steps": 0,
        "tool_calls": [],
        "tokens": 0,
        "seconds": 0.0
    }

    start = time.time()


    for _ in range(max_steps):

        response = chat(
            [
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT_V1
                }
            ] + history,
            tools=TOOLS
        )


        trace["steps"] += 1

        trace["tokens"] += response.get(
            "usage",
            {}
        ).get(
            "total_tokens",
            0
        )


        message = response["choices"][0]["message"]


        if not message.get("tool_calls"):

            history.append(
                {
                    "role": "assistant",
                    "content": message["content"]
                }
            )

            trace["seconds"] = round(
                time.time() - start,
                2
            )

            return message["content"], history, trace



        history.append(
            {
                "role": "assistant",
                "content": message.get("content") or "",
                "tool_calls": message["tool_calls"]
            }
        )


        for call in message["tool_calls"]:

            name = call["function"]["name"]

            args = json.loads(
                call["function"]["arguments"] or "{}"
            )


            try:

                function = FUNCTIONS.get(name)

                if function is None:
                    raise ValueError(
                        f"Инструмент {name} не найден"
                    )

                result = function(**args)


            except Exception as e:

                result = {
                    "status": "error",
                    "error": str(e)
                }


            trace["tool_calls"].append(name)


            history.append(
                {
                    "role": "tool",
                    "tool_call_id": call["id"],
                    "content": json.dumps(
                        result,
                        ensure_ascii=False
                    )
                }
            )


    trace["seconds"] = round(
        time.time() - start,
        2
    )


    return (
        "Не удалось выполнить задачу",
        history,
        trace
    )



def ask(user_text, history=None):

    if history is None:
        history = []


    history.append(
        {
            "role": "user",
            "content": user_text
        }
    )


    return run_agent(history)
