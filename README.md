
# Lord of the Rings MLOPS

LLM lifecycle project.

Meeting room booking agent adapted for ML/LLM lifecycle course.

Overview

This project demonstrates an end-to-end workflow for an LLM application:

LLM-based meeting room booking agent;

automated evaluation;

MLflow experiment tracking;

quality gate validation;

CI pipeline with GitHub Actions.

Project structure

app/          # Agent implementation
eval/         # Evaluation scenarios and runner
pipeline/     # MLflow evaluation and quality gate
dags/         # Airflow workflows
.github/      # CI workflows

Evaluation

Evaluation metrics are tracked with MLflow:

accuracy

token usage

latency

A quality gate checks candidate versions before promotion.

Current candidate example:

Accuracy: 0.92
Quality Gate: FAILED (threshold 0.95)

Technologies

Python

OpenAI API

MLflow

FastAPI

GitHub Actions

SQLite

pytest
