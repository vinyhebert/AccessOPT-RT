# airflow/include/queries.py
from sqlalchemy import create_engine
import os, pandas as pd

PG_URI = os.getenv("PG_URI", "postgresql+psycopg2://accessops:accessops@postgres:5432/accessops")
engine = create_engine(PG_URI)

SQL_PRESENTES = """
WITH last_io AS (
  SELECT pessoa_hash, area_id,
         MAX(CASE WHEN evento='IN' THEN event_ts END) AS last_in,
         MAX(CASE WHEN evento='OUT' THEN event_ts END) AS last_out
  FROM raw_onguard_events
  WHERE event_ts::date = CURRENT_DATE
  GROUP BY 1,2
)
SELECT area_id,
       COUNT(*) FILTER (WHERE last_in > COALESCE(last_out, '1900-01-01')::timestamptz
                        AND NOW() - last_in <= INTERVAL '12 hours') AS headcount_atual
FROM last_io
GROUP BY area_id;
"""

SQL_ATRASOS = """
-- cálculo simplificado vs escala (unir por area_id e janela_inicio)
SELECT e.area_id,
       COUNT(*) FILTER (WHERE first_ts > e.janela_inicio + (e.tolerancia_min||' minutes')::interval) AS atrasados
FROM (
   SELECT pessoa_hash, area_id, MIN(event_ts) AS first_ts
   FROM raw_onguard_events WHERE event_ts::date=CURRENT_DATE
   GROUP BY 1,2
) x
JOIN escala e ON e.area_id=x.area_id AND e.data=CURRENT_DATE
GROUP BY e.area_id;
"""


def query_df(sql: str) -> pd.DataFrame:
    with engine.begin() as conn:
        return pd.read_sql(sql, conn)