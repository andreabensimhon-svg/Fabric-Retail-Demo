# Fabric notebook source
# 01_setup_lakehouse.py

# %% [markdown]
# # Setup Lakehouse - Retail Demo
# Load CSV data into Delta tables

# %%
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_timestamp

spark = SparkSession.builder.getOrCreate()
print(f"Spark: {spark.version}")

# %%
# List raw files
spark.read.format("binaryFile").load("Files/raw/*").select("path").show(truncate=False)

# %% [markdown]
# ## Load Dimensions

# %%
# dim_stores
df_stores = spark.read.option("header", True).csv("Files/raw/dim_stores.csv")
df_stores.show()
df_stores.write.mode("overwrite").format("delta").saveAsTable("dim_stores")
print("OK: dim_stores")

# %%
# dim_products
df_products = spark.read.option("header", True).csv("Files/raw/dim_products.csv")
df_products = df_products.withColumn("price", col("price").cast("decimal(10,2)"))
df_products.show()
df_products.write.mode("overwrite").format("delta").saveAsTable("dim_products")
print("OK: dim_products")

# %% [markdown]
# ## Load Facts

# %%
# fact_sales
df_sales = spark.read.option("header", True).csv("Files/raw/fact_sales.csv")
print(f"Rows: {df_sales.count()}")

df_sales = df_sales \
    .withColumn("timestamp", to_timestamp("timestamp")) \
    .withColumn("quantity", col("quantity").cast("int")) \
    .withColumn("unit_price", col("unit_price").cast("decimal(10,2)")) \
    .withColumn("total_amount", col("total_amount").cast("decimal(10,2)"))

df_sales.printSchema()
df_sales.write.mode("overwrite").format("delta").saveAsTable("fact_sales")
print("OK: fact_sales")

# %% [markdown]
# ## Verify

# %%
spark.sql("SHOW TABLES").show()

# %%
print("=== Stats ===")
print(f"Stores: {spark.sql('SELECT COUNT(*) FROM dim_stores').collect()[0][0]}")
print(f"Products: {spark.sql('SELECT COUNT(*) FROM dim_products').collect()[0][0]}")
print(f"Transactions: {spark.sql('SELECT COUNT(*) FROM fact_sales').collect()[0][0]}")

# %%
spark.sql("""
    SELECT 
        SUM(total_amount) as total_revenue,
        COUNT(*) as transactions,
        AVG(total_amount) as avg_basket
    FROM fact_sales
""").show()

# %% [markdown]
# ## Optimize

# %%
spark.sql("OPTIMIZE dim_stores")
spark.sql("OPTIMIZE dim_products")
spark.sql("OPTIMIZE fact_sales ZORDER BY (store_id, timestamp)")
print("Tables optimized")
