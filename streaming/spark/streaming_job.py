# streaming/spark/streaming_job.py
from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col

schema = "event_ts LONG, person_id STRING, door_id STRING, area_id STRING, event_type STRING, reason_code STRING"

spark = (SparkSession.builder.appName("accessops-rt")
         .getOrCreate())

kafka_bootstrap = "kafka:9092"

df = (spark.readStream.format("kafka")
      .option("kafka.bootstrap.servers", kafka_bootstrap)
      .option("subscribe", "access.events")
      .load())

parsed = (df.selectExpr("CAST(value AS STRING) as v")
            .select(from_json(col("v"), schema).alias("j")).select("j.*"))

# TODO: janela por área e presença atual
query = (parsed.writeStream
         .format("console")
         .outputMode("append")
         .start())

query.awaitTermination()