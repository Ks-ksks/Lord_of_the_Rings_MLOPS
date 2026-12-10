import mlflow

from app.agent import TRACE
from app.database import init_db
from eval.cases import EVAL_CASES
from eval.runner import run_eval_case


mlflow.set_tracking_uri("sqlite:///mlflow.db")

mlflow.set_experiment("booking-agent-evaluation")


def main():
    init_db()
    TRACE.clear()

    results = [
        run_eval_case(*case)
        for case in EVAL_CASES
    ]

    runs_total = [
        x
        for r in results
        for x in r["runs"]
    ]

    total = len(runs_total)

    passed = sum(
        x["ok"]
        for x in runs_total
    )

    accuracy = passed / total

    avg_tokens = sum(
        x["tokens"]
        for x in runs_total
    ) / total

    avg_latency = sum(
        x["seconds"]
        for x in runs_total
    ) / total


    with mlflow.start_run(
        run_name="candidate"
    ):

        mlflow.log_metric(
            "accuracy",
            accuracy
        )

        mlflow.log_metric(
            "tokens_avg",
            avg_tokens
        )

        mlflow.log_metric(
            "latency_avg_sec",
            avg_latency
        )

        mlflow.set_tag(
            "code_version",
            "v1.0"
        )

        mlflow.set_tag(
            "eval_version",
            "v1"
        )

    print("MLflow evaluation run created")
    print(f"Accuracy: {accuracy:.3f}")
    print(f"Tokens avg: {avg_tokens:.1f}")
    print(f"Latency avg: {avg_latency:.2f}")


if __name__ == "__main__":
    main()
