# etl/load_silver_postgres.py
from etl.utils.logging import get_logger
from etl.utils.storage import read_parquet
from etl.utils.timeutils import tznow, get_cfg
from etl.utils.secrets import person_hash
import pandas as pd
import os
from sqlalchemy import create_engine

logger = get_logger("silver")

PG_URI = os.getenv("PG_URI", "postgresql+psycopg2://accessops:accessops@postgres:5432/accessops")
engine = create_engine(PG_URI)


def latest_bronze_key(prefix="bronze/"):
    # simples: leia a última partição via lista conhecida; em produção, listar via boto3
    # aqui, usamos caminho fixo para desenvolvimento
    date = tznow().strftime("%Y-%m-%d")
    return f"bronze/date={date}/events_000000.parquet"  # ou parametrizar via Airflow


def transform(df: pd.DataFrame) -> pd.DataFrame:
    # pseudonimizar pessoa
    df["pessoa_hash"] = df["person_id"].astype(str).apply(person_hash)
    # normalizar evento
    df["evento"] = df["event_type"].str.upper()
    return df[[
        "event_ts","pessoa_hash","person_id","door_id","area_id","evento","reason_code"
    ]]


def load(df: pd.DataFrame):
    with engine.begin() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS raw_onguard_events (
          event_ts timestamptz,
          pessoa_hash text,
          person_id text,
          door_id text,
          area_id text,
          evento text,
          reason_code text
        );
        """)
        df.to_sql("raw_onguard_events", con=conn, if_exists="append", index=False)


def run(bronze_key: str = None):
    # No dev, leia o arquivo de amostra local também
    try:
        if bronze_key:
            df = read_parquet(bronze_key)
        else:
            df = pd.read_csv("data/samples/onguard_events_sample.csv", parse_dates=["event_ts"])
        df = transform(df)
        load(df)
        logger.info("Silver carregado no Postgres: %d linhas", len(df))
    except Exception as e:
        logger.exception("Falha no silver: %s", e)
        raise

if __name__ == "__main__":
    run()