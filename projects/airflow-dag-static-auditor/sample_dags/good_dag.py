from datetime import datetime

with DAG(
    dag_id="good_etl_example",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["data-engineering", "gold"],
    default_args={"owner": "data-platform", "retries": 2},
) as dag:
    extract = BashOperator(task_id="extract", bash_command="echo extract")
    load = BashOperator(task_id="load", bash_command="echo load")
