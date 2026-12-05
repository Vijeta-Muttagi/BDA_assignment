from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lit, sum as spark_sum

# Create Spark session
spark = SparkSession.builder \
    .appName("PageRankSearchEngine") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# Define web graph edges: source page -> destination page
links = [
    ("A", "B"),
    ("A", "C"),
    ("B", "C"),
    ("C", "A"),
    ("C", "B"),
    ("D", "C")
]

pages = ["A", "B", "C", "D"]

edges = spark.createDataFrame(
    links, ["source", "destination"]
)

vertices = spark.createDataFrame(
    [(p,) for p in pages], ["page"]
)

print("Web Graph Edges:")
edges.show()

# Initialize PageRank scores
n = len(pages)

ranks = vertices.withColumn(
    "rank", lit(1.0 / n)
)

# Run 10 PageRank iterations with damping factor 0.85
for iteration in range(10):

    outgoing = edges.groupBy("source") \
        .count() \
        .withColumnRenamed("count", "out_degree")

    contributions = edges.join(
        ranks.select(
            col("page").alias("source"),
            "rank"
        ),
        "source"
    ).join(
        outgoing,
        "source"
    ).withColumn(
        "contribution",
        col("rank") / col("out_degree")
    )

    incoming = contributions.groupBy("destination") \
        .agg(
            spark_sum("contribution").alias("incoming_rank")
        ).withColumnRenamed("destination", "page")

    ranks = vertices.join(
        incoming, "page", "left"
    ).fillna(
        0, subset=["incoming_rank"]
    ).withColumn(
        "rank",
        lit(0.15 / n) + lit(0.85) * col("incoming_rank")
    ).select("page", "rank")

print("Final PageRank Scores:")

ranks.orderBy(
    col("rank").desc()
).show(truncate=False)

# Stop Spark
spark.stop()
