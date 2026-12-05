from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    from_json, col, window, count, sum as spark_sum
)
from pyspark.sql.types import (
    StructType, StructField, StringType,
    DoubleType, TimestampType
)

spark = SparkSession.builder \
    .appName("RealTimeFraudDetection") \
    .master("local[2]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

schema = StructType([
    StructField("transaction_id", StringType()),
    StructField("card_id", StringType()),
    StructField("amount", DoubleType()),
    StructField("city", StringType()),
    StructField("timestamp", TimestampType())
])

# Read transaction events from a local streaming directory
transactions = spark.readStream \
    .format("json") \
    .schema(schema) \
    .option("maxFilesPerTrigger", 1) \
    .load("transactions")

# Flag transactions above the example risk threshold
fraud = transactions.filter(col("amount") >= 50000)

query = fraud.writeStream \
    .format("console") \
    .outputMode("append") \
    .option("truncate", False) \
    .option("checkpointLocation", "checkpoint_fraud") \
    .start()

print("Fraud detection streaming is running.")
print("Add JSON transaction files in the transactions folder.")
print("Press Ctrl+C to stop.")

query.awaitTermination()
