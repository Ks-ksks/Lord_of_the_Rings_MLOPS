import sys
import mlflow
from mlflow.tracking import MlflowClient


mlflow.set_tracking_uri("sqlite:///mlflow.db")

client = MlflowClient()

experiment = client.get_experiment_by_name(
    "booking-agent-evaluation"
)

if experiment is None:
    raise Exception("Experiment not found")


runs = client.search_runs(
    experiment_ids=[experiment.experiment_id],
    filter_string="tags.mlflow.runName = 'candidate'",
    order_by=["attributes.start_time DESC"],
    max_results=1,
)


if not runs:
    raise Exception("Candidate run not found")


candidate_run = runs[0]

metrics = candidate_run.data.metrics

accuracy = metrics.get("accuracy")
tokens = metrics.get("tokens_avg")
latency = metrics.get("latency_avg_sec")


threshold = 0.95


print("=== QUALITY GATE ===")
print(f"Run ID: {candidate_run.info.run_id}")
print(f"Accuracy: {accuracy}")
print(f"Tokens avg: {tokens}")
print(f"Latency avg sec: {latency}")
print(f"Required threshold: {threshold}")


if accuracy >= threshold:
    print("QUALITY GATE: PASSED")
    sys.exit(0)

else:
    print("QUALITY GATE: FAILED")
    print("Reason: accuracy below threshold")
    sys.exit(1)
