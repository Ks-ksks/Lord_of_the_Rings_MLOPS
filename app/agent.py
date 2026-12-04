import json
import time

from openai import OpenAI

from app.prompts import SYSTEM_PROMPT_V1
from app.tools import (
    TOOLS,
    FUNCTIONS,
)


client = OpenAI()


TRACE = []



def run_agent(history, max_steps=5):

    trace = {
        "steps": 0,
        "tool_calls": [],
        "tokens": 0,
        "seconds": 0.0,
    }


    t0 = time.time()


    for _ in range(max_steps):


        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT_V1
                }
            ] + history,
            tools=TOOLS,
        )


        trace["steps"] += 1


        if response.usage:

            trace["tokens"] += (
                response.usage.total_tokens
            )


        msg = response.choices[0].message



        # финальный ответ

        if not msg.tool_calls:


            answer = msg.content or ""


            history.append(
                {
                    "role": "assistant",
                    "content": answer,
                }
            )


            trace["seconds"] = round(
                time.time() - t0,
                2
            )


            return answer, history, trace



        # сохраняем вызовы модели

        history.append(
            {
                "role": "assistant",
                "content": msg.content or "",
                "tool_calls": [
                    tc.model_dump()
                    for tc in msg.tool_calls
                ],
            }
        )



        for call in msg.tool_calls:


            name = call.function.name


            try:

                args = json.loads(
                    call.function.arguments
                    or "{}"
                )


                fn = FUNCTIONS.get(name)


                if fn is None:

                    raise ValueError(
                        f"Инструмента {name} нет"
                    )


                result = fn(**args)



            except (
                ValueError,
                TypeError,
                KeyError
            ) as e:


                result = {
                    "status": "error",
                    "error": str(e)
                }



            trace["tool_calls"].append(
                name
            )


            history.append(
                {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": json.dumps(
                        result,
                        ensure_ascii=False
                    ),
                }
            )



    trace["seconds"] = round(
        time.time() - t0,
        2
    )


    return (
        "Не смог решить задачу за лимит шагов. Попробуйте уточнить запрос.",
        history,
        trace,
    )





def ask(user_text, history=None):


    if history is None:

        history = []


    history.append(
        {
            "role": "user",
            "content": user_text,
        }
    )


    answer, history, trace = run_agent(
        history
    )


    TRACE.append(trace)


    return answer, history