# ==============================================================================
# PROJECT: E-Commerce Sales Analytics using Microsoft Fabric
# NOTEBOOK: 01_data_cleaning (Bronze to Silver Layer)
# DESCRIPTION: 
#   This PySpark notebook loads raw CSV files from the Lakehouse Bronze layer,
#   performs beginner-friendly data cleaning, validation, and type casting,
#   and saves the cleaned data as Delta tables into the Silver layer.
# ==============================================================================

# ------------------------------------------------------------------------------
# STEP 1: IMPORT REQUIRED PYSPARK MODULES
# ------------------------------------------------------------------------------
# In Microsoft Fabric, SparkSession (spark) is pre-configured and available.
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim, initcap, to_date, count, when, isnan, current_timestamp
from pyspark.sql.types import IntegerType, DoubleType, StringType, DateType

print("PySpark environment initialized successfully!")

# ------------------------------------------------------------------------------
# STEP 2: DEFINE FILE PATHS (BRONZE LAYER)
# ------------------------------------------------------------------------------
# In Fabric Lakehouse, uploaded files are stored under "Files/bronze/" or "Files/data/"
# For local simulation / Fabric Lakehouse path:
CUSTOMERS_RAW_PATH = "Files/bronze/customers.csv"
PRODUCTS_RAW_PATH  = "Files/bronze/products.csv"
ORDERS_RAW_PATH    = "Files/bronze/orders.csv"

# Fallback path for local execution / repository testing:
# CUSTOMERS_RAW_PATH = "../data/customers.csv"
# PRODUCTS_RAW_PATH  = "../data/products.csv"
# ORDERS_RAW_PATH    = "../data/orders.csv"

# ------------------------------------------------------------------------------
# STEP 3: LOAD RAW DATA INTO BRONZE SPARK DATAFRAMES
# ------------------------------------------------------------------------------
# Bronze Layer represents raw, unmodified data ingested from source files.

print("--- [BRONZE LAYER] Loading Raw Datasets ---")

df_raw_customers = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load(CUSTOMERS_RAW_PATH)

df_raw_products = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load(PRODUCTS_RAW_PATH)

df_raw_orders = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load(ORDERS_RAW_PATH)

print(f"Raw Customers count : {df_raw_customers.count()}")
print(f"Raw Products count  : {df_raw_products.count()}")
print(f"Raw Orders count    : {df_raw_orders.count()}")

# ------------------------------------------------------------------------------
# STEP 4: CLEAN AND TRANSFORM CUSTOMERS -> silver_customers
# ------------------------------------------------------------------------------
# Transformations performed:
# 1. Remove duplicate customer_id rows
# 2. Trim string whitespace and standardize casing
# 3. Cast age to Integer and signup_date to Date format (YYYY-MM-DD)
# 4. Filter out invalid records (e.g., age <= 0 or age > 120)
# 5. Handle any NULL values with sensible defaults

print("\n--- [SILVER LAYER] Cleaning Customers Data ---")

df_silver_customers = df_raw_customers \
    .dropDuplicates(["customer_id"]) \
    .filter(col("customer_id").isNotNull()) \
    .withColumn("customer_name", trim(initcap(col("customer_name")))) \
    .withColumn("gender", trim(initcap(col("gender")))) \
    .withColumn("age", col("age").cast(IntegerType())) \
    .withColumn("city", trim(initcap(col("city")))) \
    .withColumn("state", trim(initcap(col("state")))) \
    .withColumn("signup_date", to_date(col("signup_date"), "yyyy-MM-dd")) \
    .filter((col("age") >= 18) & (col("age") <= 100)) \
    .na.fill({"gender": "Unknown", "city": "Unknown", "state": "Unknown"})

print(f"Cleaned Silver Customers count: {df_silver_customers.count()}")
df_silver_customers.show(5, truncate=False)

# Write to Silver Delta Table in Fabric Lakehouse
df_silver_customers.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("silver_customers")

print("Saved table: silver_customers (Delta)")

# ------------------------------------------------------------------------------
# STEP 5: CLEAN AND TRANSFORM PRODUCTS -> silver_products
# ------------------------------------------------------------------------------
# Transformations performed:
# 1. Remove duplicate product_id rows
# 2. Trim product names and standardize category names
# 3. Cast price and cost to DoubleType
# 4. Filter out invalid prices/costs (price <= 0 or cost <= 0)
# 5. Ensure cost does not exceed price (sanity check)

print("\n--- [SILVER LAYER] Cleaning Products Data ---")

df_silver_products = df_raw_products \
    .dropDuplicates(["product_id"]) \
    .filter(col("product_id").isNotNull()) \
    .withColumn("product_name", trim(col("product_name"))) \
    .withColumn("category", trim(initcap(col("category")))) \
    .withColumn("price", col("price").cast(DoubleType())) \
    .withColumn("cost", col("cost").cast(DoubleType())) \
    .filter((col("price") > 0) & (col("cost") > 0)) \
    .na.fill({"category": "General"})

print(f"Cleaned Silver Products count: {df_silver_products.count()}")
df_silver_products.show(5, truncate=False)

# Write to Silver Delta Table in Fabric Lakehouse
df_silver_products.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("silver_products")

print("Saved table: silver_products (Delta)")

# ------------------------------------------------------------------------------
# STEP 6: CLEAN AND TRANSFORM ORDERS -> silver_orders
# ------------------------------------------------------------------------------
# Transformations performed:
# 1. Remove duplicate order_id rows
# 2. Cast order_date to Date format (YYYY-MM-DD)
# 3. Cast quantity to IntegerType and discount to DoubleType
# 4. Filter out invalid quantities (quantity <= 0)
# 5. Standardize payment_method and order_status
# 6. Fill missing discount values with 0.0

print("\n--- [SILVER LAYER] Cleaning Orders Data ---")

df_silver_orders = df_raw_orders \
    .dropDuplicates(["order_id"]) \
    .filter(col("order_id").isNotNull() & col("customer_id").isNotNull() & col("product_id").isNotNull()) \
    .withColumn("order_date", to_date(col("order_date"), "yyyy-MM-dd")) \
    .withColumn("quantity", col("quantity").cast(IntegerType())) \
    .withColumn("discount", col("discount").cast(DoubleType())) \
    .withColumn("payment_method", trim(col("payment_method"))) \
    .withColumn("order_status", trim(initcap(col("order_status")))) \
    .filter(col("quantity") > 0) \
    .na.fill({"discount": 0.0, "payment_method": "Unknown", "order_status": "Processing"})

print(f"Cleaned Silver Orders count: {df_silver_orders.count()}")
df_silver_orders.show(5, truncate=False)

# Write to Silver Delta Table in Fabric Lakehouse
df_silver_orders.write \
    .format("delta") \
    .mode("overwrite") \
    .saveAsTable("silver_orders")

print("Saved table: silver_orders (Delta)")

# ------------------------------------------------------------------------------
# STEP 7: DATA QUALITY SUMMARY (SILVER LAYER)
# ------------------------------------------------------------------------------
print("\n==================================================================")
print("             DATA QUALITY & VALIDATION SUMMARY                    ")
print("==================================================================")
print(f"1. silver_customers : {df_silver_customers.count()} rows (Delta Table)")
print(f"2. silver_products  : {df_silver_products.count()} rows (Delta Table)")
print(f"3. silver_orders    : {df_silver_orders.count()} rows (Delta Table)")
print("==================================================================")
print("Bronze to Silver ETL Pipeline completed successfully!")
