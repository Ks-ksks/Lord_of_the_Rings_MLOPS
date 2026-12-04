
from eval.cases import EVAL_CASES
from eval.runner import run_eval_case
from eval.metrics import eval_table


results = []


for category, name, prompts, check in EVAL_CASES:

    print(
        f"Запуск: {category} / {name}"
    )

    result = run_eval_case(
        category,
        name,
        prompts,
        check,
        runs=3
    )

    results.append(result)


print("\nРЕЗУЛЬТАТЫ\n")

print(
    eval_table(results)
)
