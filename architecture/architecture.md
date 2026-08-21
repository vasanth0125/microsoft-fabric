# Microsoft Fabric Architecture Documentation

This document explains the end-to-end architecture and Microsoft Fabric components utilized in the **E-Commerce Sales Analytics** project.

---

## 1. High-Level Architecture Flow

```
+------------------+       +------------------------+       +----------------------------+
|   SOURCE DATA    |       |   FABRIC DATA PIPELINE |       |   FABRIC LAKEHOUSE         |
|                  |  ==>  |                        |  ==>  |   (OneLake Storage)        |
| - customers.csv  |       | Copy Data Activity     |       |                            |
| - products.csv   |       | (Ingests CSV to        |       | Files/bronze/              |
| - orders.csv     |       |  Lakehouse Files)      |       | - Raw CSV datasets         |
+------------------+       +------------------------+       +--------------+-------------+
                                                                           |
                                                                           v
+------------------+       +------------------------+       +--------------+-------------+
|  POWER BI REPORT |       |  SQL ANALYTICS ENDPOINT|       |  FABRIC PYSPARK NOTEBOOK   |
|                  |  <==  |                        |  <==  |                            |
| - Direct Lake /  |       | - Serverless T-SQL     |       | - Deduplication            |
|   Import Mode    |       | - Gold Star Schema     |       | - Type Casting             |
| - Executive KPI  |       | - dim_customer         |       | - Data Quality Filters     |
|   Dashboard      |       | - dim_product          |       | - Delta Tables (Silver)    |
| - DAX Measures   |       | - fact_sales           |       |                            |
+------------------+       +------------------------+       +----------------------------+
```

---

## 2. Microsoft Fabric Core Components Explained

### 2.1 Workspace
* **What it is**: A dedicated collaborative container in Microsoft Fabric where all project assets live.
* **Role in Project**: Houses our Lakehouse, Data Pipeline, PySpark Notebooks, SQL Endpoint, Semantic Model, and Power BI reports under one unified governance boundary.

### 2.2 OneLake
* **What it is**: The "OneDrive for data" — a single, unified, SaaS-based data lake across the entire organization.
* **Role in Project**: Stores all raw files and Delta Parquet tables behind the scenes. Eliminates data silos and duplicate data copies.

### 2.3 Lakehouse
* **What it is**: An architectural component that combines the storage flexibility of a Data Lake (folders/files) with the querying power and ACID transaction support of a Data Warehouse (Delta tables).
* **Role in Project**: 
  - **Files section**: Stores raw CSV landing files (`Files/bronze/`).
  - **Tables section**: Stores managed Delta Lake tables (`silver_customers`, `silver_products`, `silver_orders`, `dim_customer`, `dim_product`, `fact_sales`).

### 2.4 Data Pipeline
* **What it is**: A cloud-based data integration orchestrator (similar to Azure Data Factory).
* **Role in Project**: Uses the **Copy Data** activity to transfer raw CSV source files into the Lakehouse storage automatically.

### 2.5 PySpark Notebook
* **What it is**: A multi-language interactive development environment powered by a managed Apache Spark cluster.
* **Role in Project**: Executes distributed data cleaning, validation, type conversions, and loads raw Bronze data into curated Silver Delta tables.

### 2.6 SQL Analytics Endpoint
* **What it is**: A read-only, serverless T-SQL query engine automatically generated on top of every Fabric Lakehouse.
* **Role in Project**: Enables data analysts and engineers to query Delta tables directly using standard SQL, define Gold Star Schema views/tables, and answer business questions without spinning up Spark clusters.

### 2.7 Power BI & Direct Lake Mode
* **What it is**: Microsoft's business intelligence and data visualization platform.
* **Role in Project**: Connects directly to Lakehouse Gold tables using **Direct Lake Mode**, reading Delta Parquet files in OneLake at in-memory speed without needing to import or refresh cached data.

---

## 3. Medallion Architecture (Bronze -> Silver -> Gold)

| Layer | Name | Format | Storage Path / Table | Purpose & Transformations |
| :--- | :--- | :--- | :--- | :--- |
| 🟫 **Bronze** | Raw Ingestion | CSV / Parquet | `Files/bronze/*.csv` | Exact replica of raw incoming source data. No transformations applied. Preserves original history. |
| 🥈 **Silver** | Cleaned & Curated | Delta Lake (ACID) | `silver_customers`<br>`silver_products`<br>`silver_orders` | Deduplicated, NULL values imputed, strict data types applied, string casing standardized, invalid quantities/prices filtered out. |
| 🥇 **Gold** | Business-Ready | Delta / Star Schema | `dim_customer`<br>`dim_product`<br>`fact_sales` | Dimensional Star Schema modeled for BI. Business metrics calculated (`sales_amount`, `profit`). Ready for executive dashboards. |

---

## 4. Dimensional Modeling (Star Schema)

The Gold layer uses a classic **Star Schema** design:

```
             +-----------------------+
             |      dim_customer     |
             |-----------------------|
             | PK  customer_id       |
             |     customer_name     |
             |     gender            |
             |     age               |
             |     city              |
             |     state             |
             |     signup_date       |
             +-----------+-----------+
                         |
                         | 1
                         |
                         | *
+--------------------+   |   +-----------------------+
|    dim_product     |   |   |       fact_sales      |
|--------------------|   |   |-----------------------|
| PK  product_id     |   |   |     order_id          |
|     product_name   |   |   | FK  customer_id       |
|     category       |   +---+ FK  product_id        |
|     price          | 1   * |     order_date        |
|     cost           |-------+     quantity          |
+--------------------+       |     price             |
                             |     discount          |
                             |     sales_amount      |
                             |     profit            |
                             |     payment_method    |
                             |     order_status      |
                             +-----------------------+
```

### Core Concepts Explained:
1. **Fact Table (`fact_sales`)**:
   - Contains numerical, measurable quantitative facts (e.g., `quantity`, `sales_amount`, `profit`, `discount`).
   - Grain: One row per customer order line.
   - Contains Foreign Keys (`customer_id`, `product_id`) referencing dimension tables.
2. **Dimension Tables (`dim_customer`, `dim_product`)**:
   - Contain descriptive context and attributes used for slicing, dicing, and filtering (e.g., customer city, state, product category).
   - Primary Keys: Unique identifiers (`customer_id`, `product_id`).
3. **Primary Key (PK)**: A column that uniquely identifies each row in a dimension table.
4. **Foreign Key (FK)**: A column in the fact table that refers to a Primary Key in a dimension table to establish relationships.
5. **Relationship**: `1-to-Many (1:*)` relationship where one customer/product can appear in many orders.
