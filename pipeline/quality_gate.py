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

accuracy = candidate_run.data.metrics["accuracy"]

threshold = 0.95

print(f"Candidate accuracy: {accuracy}")
print(f"Required threshold: {threshold}")

if accuracy >= threshold:
    print("QUALITY GATE: PASSED")
else:
    print("QUALITY GATE: FAILED")
    print("Reason: accuracy below threshold")
