# airflow/dags/d_agenda_diaria.py
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from etl.load_bronze import run as bronze_run
from etl.load_silver_postgres import run as silver_run

def _bronze(): bronze_run()

def _silver(): silver_run()

with DAG(
    dag_id="agenda_diaria",
    schedule_interval="0 3 * * *",  # D-1 diária
    start_date=datetime(2024,1,1),
    catchup=False,
    default_args={"retries":1, "retry_delay": timedelta(minutes=5)}
) as dag:
    t1 = PythonOperator(task_id="bronze", python_callable=_bronze)
    t2 = PythonOperator(task_id="silver", python_callable=_silver)
    t1 >> t2