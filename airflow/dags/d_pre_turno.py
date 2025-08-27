# airflow/dags/d_pre_turno.py
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago
from include.queries import query_df, SQL_PRESENTES
from include.alerts import send_email, send_webhook

def _pre_turno_alert():
    df = query_df(SQL_PRESENTES)
    # aqui poderíamos cruzar com escala (tabela escala carregada no Postgres)
    linhas = []
    for _, r in df.iterrows():
        linhas.append(f"Área {r['area_id']}: Presentes {int(r['headcount_atual'])}")
    body = "\n".join(linhas)
    send_email("[Reckitt] Pré-turno: headcount por área", body)
    send_webhook(f"Pré-turno:\n{body}")

with DAG(
    dag_id="pre_turno",
    schedule_interval="30 5 * * 1-6",  # ajuste via CRON conforme config
    start_date=days_ago(1),
    catchup=False,
) as dag:
    PythonOperator(task_id="emitir_alerta", python_callable=_pre_turno_alert)