from pyspark.sql import SparkSession
from pyspark.sql.functions import desc

spark = SparkSession.builder \
    .appName("WebsitePagePopularity") \
    .master("local[*]") \
    .getOrCreate()

# Create website page visit dataset
visits = [
    ("/home",), ("/home",), ("/home",), ("/home",),
    ("/products",), ("/products",), ("/products",),
    ("/about",), ("/about",),
    ("/contact",),
    ("/blog",), ("/blog",), ("/blog",), ("/blog",), ("/blog",),
    ("/login",), ("/login",), ("/login",), ("/login",),
    ("/pricing",), ("/pricing",), ("/pricing",)
]

df = spark.createDataFrame(visits, ["Page"])

print("Website Page Visit Dataset:")
df.show(truncate=False)

print("Top 5 Most Visited Pages:")
df.groupBy("Page") \
    .count() \
    .withColumnRenamed("count", "Visits") \
    .orderBy(desc("Visits")) \
    .show(5, truncate=False)

spark.stop()
