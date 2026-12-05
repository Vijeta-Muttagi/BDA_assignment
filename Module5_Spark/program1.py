from pyspark.sql import SparkSession

# Create Spark session
spark = SparkSession.builder \
    .appName("MovieReviewAnalysis") \
    .master("local[*]") \
    .getOrCreate()

# Create movie review dataset
reviews = [
    ("Excellent movie", "Positive"),
    ("Amazing acting", "Positive"),
    ("Very good story", "Positive"),
    ("Loved the movie", "Positive"),
    ("Wonderful film", "Positive"),
    ("Poor direction", "Negative"),
    ("Bad acting", "Negative"),
    ("Boring movie", "Negative"),
    ("Terrible story", "Negative"),
    ("Waste of time", "Negative")
]

columns = ["Review", "Sentiment"]

df = spark.createDataFrame(reviews, columns)

print("Movie Review Dataset:")
df.show(truncate=False)

# Count positive and negative reviews
print("Sentiment Analysis Results:")
df.groupBy("Sentiment").count().orderBy("Sentiment").show()

# Stop Spark
spark.stop()
