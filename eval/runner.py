
import time

from app.agent import ask, TRACE
from app.database import init_db, create_connection


def run_eval_case(category, name, prompts, check, runs=3):
    rows = []

    for i in range(runs):
        conn = create_connection()
        init_db(conn)

        mark = len(TRACE)
        t0 = time.time()

        history, answer = [], ""

        for p in prompts:
            answer, history = ask(p, history)

        rows.append({
            "run": i + 1,
            "ok": bool(check(answer)),
            "steps": sum(
                t["steps"] for t in TRACE[mark:]
            ),
            "tool_calls": [
                c
                for t in TRACE[mark:]
                for c in t["tool_calls"]
            ],
            "tokens": sum(
                t["tokens"] for t in TRACE[mark:]
            ),
            "seconds": round(
                time.time() - t0,
                2
            )
        })

        conn.close()

    return {
        "category": category,
        "case": name,
        "runs": rows
    }
