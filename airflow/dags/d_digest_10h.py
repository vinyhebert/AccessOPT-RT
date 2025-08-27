# airflow/dags/d_digest_10h.py
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago
from include.queries import query_df, SQL_ATRASOS
from include.alerts import send_email, send_webhook


def _digest():
    df = query_df(SQL_ATRASOS)
    body = df.to_string(index=False)
    send_email("[Reckitt] Digest 10h — ausências/atrasos", body)
    send_webhook(f"Digest 10h:\n{body}")

with DAG(
    dag_id="digest_10h",
    schedule_interval="0 10 * * *",
    start_date=days_ago(1),
    catchup=False,
) as dag:
    PythonOperator(task_id="emitir_digest", python_callable=_digest)