# etl/extract_onguard.py
"""Extrai eventos do OnGuard (DB AccessControl).
- Modo 1: DB real (pyodbc) — ajuste a conexão ODBC/SQL Server.
- Modo 2: amostra CSV local para desenvolvimento.
Saída: DataFrame com colunas padronizadas.
"""
from etl.utils.logging import get_logger
import pandas as pd
import os

logger = get_logger("extract")

# Exemplo de string ODBC (ajuste conforme seu ambiente)
# Driver=ODBC Driver 17 for SQL Server;Server=HOST,1433;Database=AccessControl;UID=usuario;PWD=senha
CONN_STR = os.getenv("ONGUARD_CONN_STR")


def extract(sample_csv: str = "data/samples/onguard_events_sample.csv") -> pd.DataFrame:
    if CONN_STR:
        import pyodbc
        q = """
        SELECT 
          E.EVENT_TIME_UTC      AS event_ts,
          E.EMPID               AS person_id,
          E.DEVID               AS reader_id,
          E.MACHINE             AS panel_id,
          E.EVENTTYPE           AS event_type_id,
          COALESCE(ET.EVTDESCR, CAST(E.EVENTTYPE AS varchar(20))) AS event_desc,
          CAST(E.ISSUECODE AS varchar(50)) AS reason_code,
          E.CARDNUM             AS cardnum
        FROM AccessControl.dbo.EVENTS AS E
        LEFT JOIN AccessControl.dbo.EVENTYPE AS ET
               ON ET.EVTYPEID = E.EVENTTYPE
        WHERE E.EVENT_TIME_UTC >= DATEADD(day, -2, SYSUTCDATETIME());
        """
        with pyodbc.connect(CONN_STR) as conn:
            return pd.read_sql(q, conn)
    else:
        logger.warning("Sem CONN_STR: usando amostra CSV %s", sample_csv)
        df = pd.read_csv(sample_csv, parse_dates=["event_ts"], comment="#", skip_blank_lines=True)
        return df

if __name__ == "__main__":
    print(extract().head())