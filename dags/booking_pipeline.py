from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime


with DAG(
    dag_id="booking_agent_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["mlops", "llm"],
) as dag:

    prepare = BashOperator(
        task_id="prepare",
        bash_command="echo 'Preparing evaluation data'",
    )

    evaluate = BashOperator(
        task_id="evaluate",
        bash_command="PYTHONPATH=. python3 pipeline/evaluate.py",
    )

    validate = BashOperator(
        task_id="validate",
        bash_command="PYTHONPATH=. python3 pipeline/quality_gate.py",
    )

    publish = BashOperator(
        task_id="publish",
        bash_command="mkdir -p artifacts && echo baseline > artifacts/production_version.txt",
    )

    prepare >> evaluate >> validate >> publish
