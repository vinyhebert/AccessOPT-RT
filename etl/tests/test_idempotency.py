# etl/tests/test_idempotency.py
from etl.load_silver_postgres import transform
import pandas as pd

def test_transform_keeps_columns():
    df = pd.DataFrame({
        "event_ts":["2024-01-01T00:00:00Z"],
        "person_id":["123"],
        "door_id":["D1"],
        "area_id":["A1"],
        "event_type":["IN"],
        "reason_code":[None],
    })
    out = transform(df)
    assert set(out.columns)=={"event_ts","pessoa_hash","person_id","door_id","area_id","evento","reason_code"}