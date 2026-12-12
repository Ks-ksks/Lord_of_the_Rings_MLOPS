
# Project Passport

## 1.  Project

Meeting room booking assistant.

## Task:
LLM-based meeting room booking agent.

## User:
Employee who wants to find and book an available meeting room.

## Current version:
Branch: candidate

Latest commit:

86375da

## 2. Technologies

Main technologies:

Python

OpenAI API

MLflow

GitHub Actions

SQLite

Dependencies are stored in:

requirements.txt

## 3. Application structure

Agent implementation:

app/
├── agent.py
├── config.py
├── prompts.py
├── tools.py
├── tool_schema.py
└── database.py

Evaluation:

eval/
├── cases.py
├── runner.py
├── metrics.py
└── run.py

Pipeline:

pipeline/
├── evaluate.py
├── mlflow_run.py
└── quality_gate.py

## 4. Evaluation

Evaluation cases are stored in:

eval/cases.py

Evaluation version:

Stored in Git repository and versioned together with source code.

The evaluation measures:

accuracy;

average token usage;

average latency.

Baseline results:

results/baseline-results.json
results/baseline-summary.md

Candidate evaluation result:

Accuracy: 0.92

Evaluation version:

v1

Evaluation cases:

eval/cases.py

The evaluation dataset contains:
- booking scenarios;
- rejection scenarios;
- search scenarios;
- cancellation scenarios;
- prompt injection and safety cases.

## 5. MLflow experiment

MLflow experiment:

booking-agent-evaluation

Tracked information:

accuracy;

token usage;

latency;

evaluation results.

Experiments contain:

baseline run;

candidate run.

Candidate run was evaluated with the quality gate.

Selected release run: baseline

MLflow run ID: 7a4cc8ea4ae14920ba910d38367f9fdd

Model and prompt versioning:

Model: gpt-4o-mini

Provider: OpenAI API

Prompt version: v1

Evaluation version: v1

## Release version

Selected release: baseline

Accuracy: 0.96

Release status: approved

MLflow tag: release_status=approved

Blocked candidate: candidate

Accuracy: 0.92

Reason: Quality gate failed because accuracy was below threshold 0.95.

## 6. Quality Gate

Quality threshold:

accuracy >= 0.95

Current candidate result:

accuracy = 0.92

Result:

QUALITY GATE: FAILED

The failed status demonstrates automatic blocking of a version that does not meet the required quality threshold.

## 7. CI Pipeline

GitHub Actions workflow:

.github/workflows/eval.yml

CI performs:

dependency installation;

environment validation;

smoke tests;

evaluation run;

MLflow evaluation;

quality gate validation;

evaluation artifact upload.

## 8. Reproducibility

Source code is version controlled with Git.

Current branch:

candidate

## Evaluation and pipeline commands:

Run evaluation:

PYTHONPATH=. python3 pipeline/evaluate.py

Run quality gate:

PYTHONPATH=. python3 pipeline/quality_gate.py

Configuration secrets are provided through environment variables.
Sensitive data and keys are excluded from the repository.

## 9. Docker

Docker image:

booking-agent

Build:

docker build -t booking-agent .

Run:

docker run booking-agent

Container command:

python -m eval.run
