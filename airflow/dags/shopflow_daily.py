from datetime import timedelta

import pendulum

from airflow import DAG
from airflow.operators.bash import BashOperator


PROJECT_DIR = "/opt/airflow/shopflow"

VENV = "/opt/airflow/shopflow-venv"

PREFIX = f"set -euo pipefail; export PATH={VENV}/bin:$PATH; "


default_args = {
    "owner": "data-engineering",
    "retries": 1,
    "retry_delay": timedelta(seconds=30),
    "execution_timeout": timedelta(minutes=10),
}


with DAG(
    dag_id="shopflow_daily",
    description="ShopFlow daily ELT pipeline",
    start_date=pendulum.datetime(2026, 12, 1, tz="UTC"),
    schedule="0 5 * * *",
    catchup=False,
    max_active_runs=1,
    dagrun_timeout=timedelta(minutes=30),
    default_args=default_args,
    tags=["shopflow", "dataops", "elt"],
) as dag:

    load_postgres = BashOperator(
        task_id="load_postgres",
        bash_command=PREFIX + "python -m ingestion.load_postgres",
        cwd=PROJECT_DIR,
    )

    load_api = BashOperator(
        task_id="load_api",
        bash_command=PREFIX + "python -m ingestion.load_api",
        cwd=PROJECT_DIR,
    )

    load_returns = BashOperator(
        task_id="load_returns",
        bash_command=PREFIX + "python -m ingestion.load_returns",
        cwd=PROJECT_DIR,
    )

    quality_gate = BashOperator(
        task_id="quality_gate",
        bash_command=PREFIX + (
            "python -m scripts.run_dbt build "
            "--select path:models/staging assert_ingestion_freshness "
            "--indirect-selection cautious"
        ),
        cwd=PROJECT_DIR,
    )

    dbt_build = BashOperator(
        task_id="dbt_build",
        bash_command=PREFIX + "python -m scripts.run_dbt build",
        cwd=PROJECT_DIR,
    )

    [load_postgres, load_api, load_returns] >> quality_gate >> dbt_build