import mlflow
from datetime import date
import subprocess


mlflow.set_tracking_uri("sqlite:///mlflow.db")

mlflow.set_experiment("booking-agent-evaluation")


def get_git_commit():
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"]
        ).decode().strip()
    except Exception:
        return "unknown"


def create_run(version, accuracy, latency, tokens, release_status):

    with mlflow.start_run(run_name=version):

        # Metrics
        mlflow.log_metric("accuracy", accuracy)
        mlflow.log_metric("latency_avg_sec", latency)
        mlflow.log_metric("tokens_avg", tokens)

        # Parameters
        mlflow.log_param("version", version)
        mlflow.log_param("date", str(date.today()))
        mlflow.log_param("model", "gpt-4o-mini")
        mlflow.log_param("prompt_version", "v1")
        mlflow.log_param("eval_version", "v1")

        # Tags
        mlflow.set_tag("code_version", "v1.0")
        mlflow.set_tag("eval_version", "v1")
        mlflow.set_tag("git_commit", get_git_commit())
        mlflow.set_tag("release_status", release_status)


create_run(
    "baseline",
    accuracy=0.96,
    latency=3,
    tokens=1800,
    release_status="approved"
)


create_run(
    "candidate",
    accuracy=0.92,
    latency=3,
    tokens=2500,
    release_status="blocked",
)


print("MLflow runs created")
