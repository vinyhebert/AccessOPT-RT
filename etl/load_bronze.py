# etl/load_bronze.py
from etl.utils.logging import get_logger
from etl.utils.storage import write_parquet
from etl.utils.timeutils import tznow
from etl.extract_onguard import extract
import pandas as pd

logger = get_logger("bronze")


def run():
    df = extract()
    # normalização básica
    df.columns = [
        "event_ts",
        "person_id",
        "door_id",
        "area_id",
        "event_type",
        "reason_code",
    ]
    df = df.sort_values("event_ts")

    now = tznow()
    key = f"bronze/date={now:%Y-%m-%d}/events_{now:%H%M%S}.parquet"
    write_parquet(df, key)
    logger.info("Gravado bronze: s3://accessops/%s (%d linhas)", key, len(df))

if __name__ == "__main__":
    run()