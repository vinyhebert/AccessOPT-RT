# etl/utils/storage.py
import io, os
import pandas as pd
import boto3

BUCKET = os.getenv("MINIO_BUCKET", "accessops")
ENDPOINT = os.getenv("AWS_S3_ENDPOINT", "http://localhost:9000")

s3 = boto3.client(
    "s3",
    endpoint_url=ENDPOINT,
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID", "admin"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY", "adminadmin"),
)

def write_parquet(df: pd.DataFrame, key: str):
    buffer = io.BytesIO()
    df.to_parquet(buffer, index=False)
    buffer.seek(0)
    s3.put_object(Bucket=BUCKET, Key=key, Body=buffer.getvalue())


def read_parquet(key: str) -> pd.DataFrame:
    obj = s3.get_object(Bucket=BUCKET, Key=key)
    return pd.read_parquet(io.BytesIO(obj["Body"].read()))