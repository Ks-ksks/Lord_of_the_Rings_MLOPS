import json
import time

from app.config import chat
from app.prompts import SYSTEM_PROMPT
from app.tool_schema import TOOLS
from app.tools import FUNCTIONS

TRACE = []


def run_agent(history, max_steps=5):
    trace = {"steps": 0, "tool_calls": [], "tokens": 0, "seconds": 0.0}
    t0 = time.time()
    for _ in range(max_steps):
        response = chat([{"role": "system", "content": SYSTEM_PROMPT}] + history, tools=TOOLS)
        trace["steps"] += 1
        trace["tokens"] += response.get("usage", {}).get("total_tokens", 0)
        msg = response["choices"][0]["message"]
        if not msg.get("tool_calls"):
            history.append({"role": "assistant", "content": msg["content"]})
            trace["seconds"] = round(time.time() - t0, 2)
            return msg["content"], history, trace
        history.append({"role": "assistant", "content": msg.get("content") or "",
                        "tool_calls": msg["tool_calls"]})
        for call in msg["tool_calls"]:
            name = call["function"]["name"]
            try:
                args = json.loads(call["function"]["arguments"] or "{}")
                fn = FUNCTIONS.get(name)
                if fn is None:
                    raise ValueError(f"Инструмента «{name}» нет. Доступны: {', '.join(FUNCTIONS)}")
                result = fn(**args)
            except (ValueError, TypeError, KeyError) as e:
                result = {"status": "error", "error": str(e)}
            trace["tool_calls"].append(name)
            print(f"Вызов: {name} {args}")
            print(f"Ответ: {str(result)[:110]}")
            history.append({"role": "tool", "tool_call_id": call["id"],
                            "content": json.dumps(result, ensure_ascii=False)})
    trace["seconds"] = round(time.time() - t0, 2)
    return (f"Не смог решить задачу за лимит шагов. Попробуйте упростить запрос."), history, trace


def ask(user_text, history=None):
    if history is None:
        history = []
    history.append({"role": "user", "content": user_text})
    answer, history, trace = run_agent(history)
    TRACE.append(trace)
    print(f"Пользователь: {user_text}")
    print(f"Агент: {answer}\n")
    return answer, history
