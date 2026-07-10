from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="sales_pipeline",
    schedule=None,
    catchup=False,
    start_date=datetime(2026, 7, 1),
    default_args={
        "owner": "Sayyam",
        "retries": 1,
    },
) as dag:
    generate_sales_data = BashOperator(
        task_id="generate_sales_data",
        bash_command="cd /opt/airflow/project && python -m scripts.generate_data",
    )

    load_to_postgres = BashOperator(
        task_id="load_to_postgres",
        bash_command='echo "Loading CSVs into PostgreSQL"',
    )

    run_dbt_models = BashOperator(
        task_id="run_dbt_models",
        bash_command='echo "Running dbt models"',
    )

    refresh_superset = BashOperator(
        task_id="refresh_superset",
        bash_command='echo "Refreshing Superset"',
    )

    generate_sales_data >> load_to_postgres >> run_dbt_models >> refresh_superset
