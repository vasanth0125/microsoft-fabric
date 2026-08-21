# E-Commerce Sales Analytics using Microsoft Fabric

[![Microsoft Fabric](https://img.shields.io/badge/Microsoft%20Fabric-Lakehouse-blue.svg)](https://www.microsoft.com/en-us/microsoft-fabric)
[![Apache Spark](https://img.shields.io/badge/Apache%20Spark-PySpark-E25A1C.svg)](https://spark.apache.org/)
[![Delta Lake](https://img.shields.io/badge/Storage-Delta%20Lake-00A4EF.svg)](https://delta.io/)
[![Power BI](https://img.shields.io/badge/BI-Power%20BI%20DirectLake-F2C811.svg)](https://powerbi.microsoft.com/)
[![SQL](https://img.shields.io/badge/Query%20Engine-T--SQL-CC292B.svg)](https://learn.microsoft.com/en-us/sql/t-sql/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

> An end-to-end, beginner-to-intermediate Data Engineering and Analytics project implementing **Medallion Architecture (Bronze -> Silver -> Gold)** in **Microsoft Fabric**, featuring **PySpark data cleaning**, **SQL Star Schema transformation**, and a **Power BI Executive Dashboard**.

---

## 📌 Table of Contents
1. [Project Overview](#-project-overview)
2. [Business Problem](#-business-problem)
3. [Architecture & Data Flow](#-architecture--data-flow)
4. [Dataset Description](#-dataset-description)
5. [Medallion Architecture Implementation](#-medallion-architecture-implementation)
6. [Star Schema Data Model](#-star-schema-data-model)
7. [Key Business SQL Queries](#-key-business-sql-queries)
8. [Power BI Dashboard & DAX](#-power-bi-dashboard--dax)
9. [Data Quality & Validation](#-data-quality--validation)
10. [Key Business Insights](#-key-business-insights)
11. [Repository Structure](#-repository-structure)
12. [Step-by-Step Setup Guide](#-step-by-step-setup-guide)
13. [Interview Resources](#-interview-resources)

---

## 📖 Project Overview

This project implements an end-to-end data analytics pipeline for a multi-category Indian e-commerce enterprise. Raw transaction, product, and customer datasets are ingested into a **Microsoft Fabric Lakehouse (Bronze Layer)**, cleaned and validated using **PySpark (Silver Layer)**, modeled into a dimensional **Star Schema using SQL (Gold Layer)**, and visualized in an interactive **Power BI Dashboard** via **Direct Lake Mode**.

---

## 💼 Business Problem

Modern e-commerce platforms handle thousands of daily transactions across diverse product lines and geographic zones. Without a unified data engineering pipeline, companies face:
* **Fragmented Data**: Disconnected customer demographics, order histories, and product margins.
* **Data Quality Issues**: Duplicate orders, missing values, inconsistent casing, and invalid price/quantity entries.
* **Delayed Decision Making**: Lack of real-time insights into high-margin categories, customer geographic distribution, payment method preferences, and order cancellation rates.

This project resolves these challenges by automating data ingestion, cleansing, dimensional modeling, and interactive reporting.

---

## 🏗️ Architecture & Data Flow

```text
[ Source CSV Files ]
   │  (customers.csv, products.csv, orders.csv)
   ▼
[ Fabric Data Pipeline ] (Copy Data Activity)
   │
   ▼
[ Lakehouse - Bronze Layer ] (Raw Files in OneLake)
   │
   ▼
[ PySpark Notebook ] (Deduplication, Type Casting, Data Cleaning)
   │
   ▼
[ Lakehouse - Silver Layer ] (Delta Tables: silver_customers, silver_products, silver_orders)
   │
   ▼
[ SQL Analytics Endpoint ] (Star Schema Modeling, Business Calculations)
   │
   ▼
[ Lakehouse - Gold Layer ] (dim_customer, dim_product, fact_sales)
   │
   ▼
[ Power BI Dashboard ] (Direct Lake / DAX Measures & Executive KPIs)
```

---

## 📂 Dataset Description

The project uses three synthetic datasets modeled on Indian e-commerce retail with INR (₹) currency:

| Dataset | Records | Attributes | Description |
| :--- | :--- | :--- | :--- |
| **`customers.csv`** | 500 | `customer_id`, `customer_name`, `gender`, `age`, `city`, `state`, `signup_date` | Demographic details of registered Indian shoppers across 20 cities and 13 states. |
| **`products.csv`** | 50 | `product_id`, `product_name`, `category`, `price`, `cost` | Catalog items across Electronics, Clothing, Grocery, Home Appliances, and Accessories with price and cost in INR. |
| **`orders.csv`** | 5,000 | `order_id`, `customer_id`, `product_id`, `order_date`, `quantity`, `discount`, `payment_method`, `order_status` | Transaction records from 2023 to 2024 with payment types (UPI, Credit Card, etc.) and fulfillment statuses. |

---

## 🥉🥈🥇 Medallion Architecture Implementation

### 1. 🟫 Bronze Layer (Raw Data)
* **Definition**: Raw, unmodified data landed directly from source files.
* **Location**: Lakehouse `Files/bronze/` directory.
* **Goal**: Maintain full historical fidelity without modifications.

### 2. 🥈 Silver Layer (Cleaned Delta Tables)
* **Definition**: Cleaned, standardized, validated tabular data stored as Delta Lake format.
* **Key PySpark Cleaning Steps** ([`data_cleaning.ipynb`](notebooks/data_cleaning.ipynb)):
  - **Deduplication**: Removed duplicate `customer_id`, `product_id`, and `order_id` records.
  - **Type Casting**: Converted dates to `DateType`, quantities/ages to `IntegerType`, prices/costs/discounts to `DoubleType`.
  - **Text Standardization**: Applied `trim()` and `initcap()` to customer names, cities, states, and product categories.
  - **Value Filtering**: Filtered out invalid quantities (`quantity <= 0`), invalid prices (`price <= 0`), and invalid ages.
  - **Null Handling**: Imputed missing categorical attributes with default values.

### 3. 🥇 Gold Layer (Curated Business-Ready Data)
* **Definition**: Aggregated, enriched Star Schema tables ready for consumption by Power BI and business analysts.
* **SQL Transformations** ([`gold_tables.sql`](sql/gold_tables.sql)):
  - Created `dim_customer` and `dim_product`.
  - Created `fact_sales` with business metrics:
    - `sales_amount = quantity * price * (1 - discount)`
    - `profit = sales_amount - (quantity * cost)`

---

## ⭐ Star Schema Data Model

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

* **Fact Table (`fact_sales`)**: Stores measurable transactional metrics (`quantity`, `sales_amount`, `profit`).
* **Dimension Tables (`dim_customer`, `dim_product`)**: Store descriptive context for filtering and grouping.
* **Relationships**: One-to-Many (`1:*`) relationships from Dimensions to Fact table.

---

## 📊 Key Business SQL Queries

Sample queries from [`sql/business_queries.sql`](sql/business_queries.sql):

### 1. Overall Revenue & Profit Summary
```sql
SELECT 
    ROUND(SUM(sales_amount), 2) AS total_sales_inr,
    ROUND(SUM(profit), 2)       AS total_profit_inr,
    COUNT(DISTINCT order_id)    AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers
FROM fact_sales;
```

### 2. Category Performance & Margin Analysis
```sql
SELECT 
    p.category,
    COUNT(DISTINCT f.order_id)                                  AS total_orders,
    SUM(f.quantity)                                             AS total_units,
    ROUND(SUM(f.sales_amount), 2)                               AS total_sales_inr,
    ROUND(SUM(f.profit), 2)                                     AS total_profit_inr,
    ROUND((SUM(f.profit) / SUM(f.sales_amount)) * 100.0, 2)     AS profit_margin_pct
FROM fact_sales f
JOIN dim_product p ON f.product_id = p.product_id
GROUP BY p.category
ORDER BY total_sales_inr DESC;
```

---

## 📈 Power BI Dashboard & DAX

The **E-Commerce Sales Dashboard** provides visual drill-down capabilities across multiple dimensions:

### Core DAX Measures ([`dax_measures.md`](powerbi/dax_measures.md))
* **Total Sales**: `Total Sales = SUM(fact_sales[sales_amount])`
* **Total Profit**: `Total Profit = SUM(fact_sales[profit])`
* **Total Orders**: `Total Orders = DISTINCTCOUNT(fact_sales[order_id])`
* **Total Customers**: `Total Customers = DISTINCTCOUNT(fact_sales[customer_id])`
* **Average Order Value (AOV)**: `Average Order Value = DIVIDE([Total Sales], [Total Orders], 0)`
* **Profit Margin (%)**: `Profit Margin = DIVIDE([Total Profit], [Total Sales], 0)`

### Visual Layout
1. **Top KPI Cards**: Total Sales (₹1.90 Cr), Total Profit (₹73.77 L), Total Orders (5,000), Total Customers (500), AOV (₹3,801).
2. **Visual 1**: Monthly Sales & Profit Trend (Line & Clustered Column).
3. **Visual 2**: Sales and Profit by Category (Clustered Bar).
4. **Visual 3**: Top 5 Products by Revenue (Horizontal Bar).
5. **Visual 4**: Geographic Sales by State (Horizontal Bar / Map).
6. **Visual 5**: Order Status Breakdown (Donut Chart - 78.1% Delivered).
7. **Visual 6**: Sales by Payment Method (Donut Chart - 44.4% UPI).

---

## 🔍 Data Quality & Validation

A dedicated validation suite ([`data_quality_checks.py`](data_quality/data_quality_checks.py)) tests data integrity:
* **Primary Key Uniqueness**: Verified zero duplicate keys in Customers, Products, and Orders.
* **Null Check**: Confirmed 0 null values in critical key fields.
* **Referential Integrity**: 100% of foreign keys in `orders.csv` match valid dimension records.
* **Value Rules**: Validated `quantity > 0`, `price > 0`, `cost > 0`, `discount between 0 and 1`, and `age >= 18`.

---

## 💡 Key Business Insights

Based on analytical execution of the Gold Star Schema:

1. **Revenue Leaders**: **Electronics** (₹82.54 Lakhs) and **Home Appliances** (₹62.09 Lakhs) drive **76.1%** of gross sales.
2. **Profit Margin Champions**: **Clothing** (55.5% margin) and **Accessories** (55.5% margin) deliver the highest profit margins despite lower unit prices.
3. **Top Grossing Product**: The **4K LED Smart TV 43 inch** generated ₹37.86 Lakhs across 140 orders.
4. **Payment Preferences**: **UPI** is the undisputed payment leader in India, capturing **44.4%** of transactions (₹85.38 Lakhs), followed by Credit Card at **24.9%**.
5. **Geographic Distribution**: **Tamil Nadu** (₹24.41 Lakhs), **Maharashtra** (₹23.88 Lakhs), and **Uttar Pradesh** (₹21.45 Lakhs) represent the top 3 state markets.
6. **Order Fulfillment**: **78.1%** of orders were successfully delivered, with a **7.5%** cancellation rate.

---

## 📁 Repository Structure

```text
ecommerce-sales-fabric/
│
├── README.md                          # Main project documentation
├── interview_questions.md             # 30 Fresher-level Interview Q&As (Fabric, SQL, Power BI)
├── two_minute_explanation.md          # 2-Minute Interview Elevator Pitch
│
├── data/                              # Source CSV datasets (Indian E-Commerce)
│   ├── customers.csv                  # 500 customers
│   ├── products.csv                   # 50 products
│   └── orders.csv                     # 5,000 orders
│
├── notebooks/                         # PySpark Lakehouse Data Cleaning
│   ├── data_cleaning.ipynb            # Jupyter Notebook format for Fabric
│   └── data_cleaning.py               # Plain PySpark script with detailed comments
│
├── sql/                               # SQL Transformation & Business Queries
│   ├── gold_tables.sql                # Star Schema DDL/CTAS definitions
│   └── business_queries.sql           # 10 business KPI queries + CTE examples
│
├── powerbi/                           # Power BI Analytics & Reporting
│   ├── dax_measures.md                # DAX formulas, formatting, and explanations
│   └── dashboard_design_guide.md      # Canvas wireframe, layout, and visual configs
│
├── architecture/                      # Architecture Documentation
│   └── architecture.md                # Deep-dive into Fabric, OneLake, Medallion & Star Schema
│
├── data_quality/                      # Data Quality Validation Suite
│   └── data_quality_checks.py         # Automated validation script
│
└── screenshots/                       # Visual Artifacts & Placeholders
    └── README.md                      # Guide for attaching screenshots
```

---

## 🚀 Step-by-Step Setup Guide

### Running in Microsoft Fabric:
1. **Create Workspace**: Open Microsoft Fabric and create a new workspace named `ws-ecommerce-analytics`.
2. **Create Lakehouse**: Create a Lakehouse named `lh_ecommerce`.
3. **Upload Raw Data**: In Lakehouse Explorer, navigate to `Files`, create a folder named `bronze`, and upload `customers.csv`, `products.csv`, and `orders.csv`.
4. **Run Data Cleaning Notebook**: Import `notebooks/data_cleaning.ipynb`, attach it to `lh_ecommerce`, and run all cells to produce Silver Delta tables.
5. **Create Gold Tables in SQL Endpoint**: Switch to the **SQL Analytics Endpoint** of `lh_ecommerce`, open a new SQL query, paste `sql/gold_tables.sql`, and execute.
6. **Run Analytics Queries**: Execute queries from `sql/business_queries.sql` to verify KPIs.
7. **Build Power BI Dashboard**: Click **New Semantic Model** or open Power BI Desktop, connect to the Lakehouse via **Direct Lake Mode**, create DAX measures from `powerbi/dax_measures.md`, and assemble visuals following `powerbi/dashboard_design_guide.md`.

---

## 🎯 Interview Resources

* 📋 [30 Fresher-Level Interview Questions & Answers](interview_questions.md)
* ⏱️ [2-Minute Project Elevator Pitch](two_minute_explanation.md)
* 🏛️ [Fabric Architecture Deep-Dive](architecture/architecture.md)

---

## 📜 License
This project is open-source and available under the [MIT License](LICENSE).
