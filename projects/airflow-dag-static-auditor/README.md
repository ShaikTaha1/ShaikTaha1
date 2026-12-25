# Airflow DAG Static Auditor

[![CI](https://github.com/ShaikTaha1/ShaikTaha1/actions/workflows/ci.yml/badge.svg)](https://github.com/ShaikTaha1/ShaikTaha1/actions)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Airflow](https://img.shields.io/badge/Airflow-CI%20Governance-017CEE?style=flat-square&logo=apacheairflow&logoColor=white)
![Dependencies](https://img.shields.io/badge/Runtime%20Deps-Zero-success?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

Zero-dependency Python **AST static linter for Apache Airflow DAGs** — no Airflow installation, database, or code execution required. Parses DAG files safely with Python's `ast` module and catches high-impact production, security, and scheduling anti-patterns right inside pull-request CI checks.

## Architecture

```mermaid
flowchart LR
    A["dags/*.py"] --> B["Python AST Parser\n(safe — never imports DAGs)"]
    B --> C["Governance Rules Engine\n(top-level I/O, secrets, catchup,\nstart_date, retries, tags, task_ids)"]
    C --> D["JSON Audit Report"]
    C --> E["CI Gate Exit Code\n(0=PASS, 1=FAIL)"]
```

## Rules Enforced

| Rule | Severity | Why It Matters |
| --- | --- | --- |
| `HARDCODED_SECRET` | `CRITICAL` | Flags string literals assigned to `*_api_key`, `*_password`, `*_secret`, or `*_token` variables; forces Airflow Connections / Secrets Backends. |
| `TOP_LEVEL_IO` | `HIGH` | Catches top-level calls on `requests`, `urllib`, `psycopg2`, `boto3`, `snowflake`, or `pyodbc` that run on every scheduler parse cycle. |
| `DYNAMIC_START_DATE` | `HIGH` | Flags `start_date=datetime.now()` / `today()`, which breaks interval scheduling and retries. |
| `DUPLICATE_TASK_ID` | `HIGH` | Detects duplicate `task_id` literals within the same DAG file before deployment crashes parsing. |
| `CATCHUP_ENABLED` | `MEDIUM` | Flags `catchup=True` to prevent accidental historical backfill storms on deploy. |
| `MISSING_RETRIES` | `MEDIUM` | Warns when `default_args` omits `retries` for transient cloud/network failures. |
| `MISSING_DEFAULT_ARGS` | `MEDIUM` | Warns when a DAG defines no `default_args` dictionary at all. |
| `MISSING_TAGS` / `MISSING_OWNER` | `LOW` | Improves catalog filtering, alert routing, and ownership visibility. |

## Quick Start

```bash
# Audit DAGs and fail CI if any anti-pattern is detected (exit code 1)
python3 -m dag_auditor.cli audit --dags-dir sample_dags

# Report findings without failing the shell exit code
python3 -m dag_auditor.cli audit --dags-dir sample_dags --allow-findings

# Run automated tests
python3 -m unittest discover -s tests -v
```

## Sample Output

```json
{
  "files_scanned": 2,
  "finding_count": 6,
  "status": "FAIL",
  "findings": [
    {"file": "bad_dag.py", "line": 5, "rule": "TOP_LEVEL_IO", "severity": "HIGH", "message": "Top-level call on 'requests' runs on every scheduler parse cycle."},
    {"file": "bad_dag.py", "line": 7, "rule": "CATCHUP_ENABLED", "severity": "MEDIUM", "message": "catchup=True can trigger unintended historical backfills on deploy."},
    {"file": "bad_dag.py", "line": 7, "rule": "DYNAMIC_START_DATE", "severity": "HIGH", "message": "Dynamic start_date (now()/today()) breaks Airflow scheduling semantics."},
    {"file": "bad_dag.py", "line": 7, "rule": "MISSING_RETRIES", "severity": "MEDIUM", "message": "default_args omits 'retries'; transient failures will not auto-retry."},
    {"file": "bad_dag.py", "line": 7, "rule": "MISSING_TAGS", "severity": "LOW", "message": "DAG is missing tags=[...] for catalog filtering and ownership."},
    {"file": "bad_dag.py", "line": 14, "rule": "DUPLICATE_TASK_ID", "severity": "HIGH", "message": "Duplicate task_id 'extract' (first seen on line 13)."}
  ]
}
```

## Use in GitHub Actions

```yaml
- name: Audit Airflow DAGs
  run: python -m dag_auditor.cli audit --dags-dir dags/
```

## Repository Structure

```text
airflow-dag-static-auditor/
├── .github/workflows/ci.yml      # GitHub Actions CI
├── dag_auditor/
│   ├── cli.py                    # CLI entrypoint (`audit`)
│   └── rules.py                  # AST rule definitions and directory scanner
├── sample_dags/
│   ├── bad_dag.py                # Intentionally flawed DAG covering 6 rules
│   └── good_dag.py               # Clean DAG passing with 0 findings
├── tests/test_rules.py
├── LICENSE
└── pyproject.toml
```

## Author & License

MIT License — **Taha Shaik** ([LinkedIn](https://www.linkedin.com/in/shaiktaha) · [GitHub](https://github.com/ShaikTaha1))
