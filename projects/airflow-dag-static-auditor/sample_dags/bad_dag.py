from datetime import datetime

import requests

requests.get("https://example.com/config")

with DAG(
    dag_id="bad_etl_example",
    start_date=datetime.now(),
    catchup=True,
    default_args={"owner": "data-eng"},
) as dag:
    t1 = BashOperator(task_id="extract", bash_command="echo hi")
    t2 = BashOperator(task_id="extract", bash_command="echo dup")
