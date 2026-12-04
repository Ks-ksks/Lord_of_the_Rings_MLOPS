import json

from app.agent import TRACE
from app.database import init_db
from eval.cases import EVAL_CASES
from eval.runner import run_eval_case
from eval.metrics import eval_table


def main():
    init_db()
    TRACE.clear()
    RESULTS = [run_eval_case(*case) for case in EVAL_CASES]
    json.dump(RESULTS, open("eval_results.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)

    print(eval_table(RESULTS))

    runs_total = [x for r in RESULTS for x in r["runs"]]
    ok_total = sum(x["ok"] for x in runs_total)
    print(f"\nИтого: {ok_total}/{len(runs_total)} успешных прогонов")


if __name__ == "__main__":
    main()
