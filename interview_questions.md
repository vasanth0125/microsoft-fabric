# Fresher Data Engineer Interview Questions & Answers

This document provides **30 concise, interview-ready questions and answers** across Microsoft Fabric, SQL, and Power BI.

---

## Category 1: Microsoft Fabric (10 Q&As)

### Q1. What is Microsoft Fabric?
**Answer:** Microsoft Fabric is an all-in-one, cloud-based SaaS analytics platform that unifies data engineering, data warehousing, data integration, real-time analytics, and Power BI into a single integrated environment with a shared OneLake storage layer.

### Q2. What is OneLake?
**Answer:** OneLake is the unified data lake for the entire organization in Microsoft Fabric. Often referred to as "OneDrive for data," it eliminates data duplication by providing a single logical storage location for all analytics workloads.

### Q3. What is a Lakehouse in Microsoft Fabric?
**Answer:** A Lakehouse combines the storage capabilities of a data lake with the querying, schema enforcement, and ACID transaction benefits of a data warehouse. It stores unstructured/semi-structured files in a `Files` section and structured tabular data as Delta Lake tables in a `Tables` section.

### Q4. What is a Data Pipeline?
**Answer:** A Data Pipeline in Fabric is a workflow orchestration tool used to automate data movement and transformation tasks. In this project, I used the Copy Data activity to ingest raw CSV source files into Lakehouse Bronze storage.

### Q5. What is a Fabric Notebook?
**Answer:** A Fabric Notebook is an interactive development interface powered by Apache Spark. It allows engineers to write PySpark, SQL, Scala, or R code to explore, clean, and transform large datasets across Lakehouse layers.

### Q6. What is Medallion Architecture?
**Answer:** Medallion Architecture is a data design pattern that organizes data into three distinct layers of increasing quality: **Bronze** (raw ingested data), **Silver** (cleaned and standardized data), and **Gold** (curated, business-ready star schema tables).

### Q7. What are the Bronze, Silver, and Gold layers in your project?
**Answer:**
* **Bronze**: Raw unmodified CSV files (`customers.csv`, `products.csv`, `orders.csv`).
* **Silver**: Cleaned Delta tables (`silver_customers`, `silver_products`, `silver_orders`) with duplicates removed, types cast, and nulls handled via PySpark.
* **Gold**: Business-ready Star Schema (`dim_customer`, `dim_product`, `fact_sales`) with calculated business metrics (`sales_amount`, `profit`).

### Q8. Why did you use PySpark in your project?
**Answer:** PySpark was chosen for distributed data cleaning and transformation in the Silver layer because it handles large-scale data processing efficiently and natively writes data in high-performance Delta Lake format with ACID transactions.

### Q9. What is the SQL Analytics Endpoint?
**Answer:** The SQL Analytics Endpoint is a serverless, read-only T-SQL engine automatically generated on top of a Fabric Lakehouse. It allows engineers and analysts to query Delta tables directly using standard T-SQL without moving data or starting Spark clusters.

### Q10. How does Power BI connect with Microsoft Fabric?
**Answer:** Power BI connects to Microsoft Fabric using **Direct Lake Mode**. In Direct Lake mode, Power BI reads Delta Parquet files directly from OneLake storage into memory without importing data or sending slow DirectQuery queries, giving maximum performance.

---

## Category 2: SQL & Data Modeling (10 Q&As)

### Q1. What is a SQL JOIN?
**Answer:** A JOIN clause is used to combine rows from two or more tables based on a related column between them.

### Q2. What is the difference between INNER JOIN and LEFT JOIN?
**Answer:**
* **INNER JOIN**: Returns only the rows where there is a matching value in both tables.
* **LEFT JOIN**: Returns all rows from the left table and the matched rows from the right table. Unmatched right table columns return `NULL`.

### Q3. What is the GROUP BY clause?
**Answer:** `GROUP BY` groups rows that have the same values in specified columns into summary rows, allowing aggregate functions like `SUM()`, `COUNT()`, `AVG()`, or `MAX()` to calculate metrics per group.

### Q4. What is the WHERE clause?
**Answer:** `WHERE` is used to filter individual rows before any grouping or aggregation takes place based on specified conditions.

### Q5. What is the difference between WHERE and HAVING?
**Answer:**
* `WHERE` filters rows *before* aggregation.
* `HAVING` filters aggregated groups *after* the `GROUP BY` clause has been executed (e.g., `HAVING SUM(sales_amount) > 50000`).

### Q6. What is a Primary Key?
**Answer:** A Primary Key is a column or set of columns that uniquely identifies each record in a table. It cannot contain `NULL` values and must contain unique values (e.g., `customer_id` in `dim_customer`).

### Q7. What is a Foreign Key?
**Answer:** A Foreign Key is a column in one table that references the Primary Key of another table, creating a referential relationship between the two tables (e.g., `customer_id` in `fact_sales`).

### Q8. What is a Fact Table?
**Answer:** A Fact table contains numerical, quantitative measurements and business metrics (facts) of a business process, along with foreign keys connecting to dimension tables (e.g., `fact_sales` with `sales_amount`, `profit`, `quantity`).

### Q9. What is a Dimension Table?
**Answer:** A Dimension table contains descriptive contextual attributes (textual/demographic data) used to slice, filter, and analyze the facts (e.g., `dim_customer` with `city`, `state`, `gender`).

### Q10. What is a Star Schema?
**Answer:** A Star Schema is a dimensional data modeling architecture where a central Fact table is surrounded by and directly connected to multiple Dimension tables via 1-to-many relationships, resembling a star. It simplifies reporting and optimizes query performance.

---

## Category 3: Power BI & DAX (10 Q&As)

### Q1. What is Power BI?
**Answer:** Power BI is a Microsoft business intelligence tool used to connect to data sources, transform data, build relational data models, and create interactive visual reports and dashboards.

### Q2. What is DAX?
**Answer:** DAX (Data Analysis Expressions) is a formula expression language used in Power BI, Analysis Services, and Power Pivot to define custom calculations, measures, and calculated columns.

### Q3. What is a DAX Measure?
**Answer:** A DAX measure is a dynamic calculation evaluated on the fly based on the current filter context of the visual or user selection (e.g., `Total Sales = SUM(fact_sales[sales_amount])`). It does not consume RAM until computed.

### Q4. What is the difference between a Calculated Column and a Measure?
**Answer:**
* **Calculated Column**: Evaluated row-by-row during data refresh and stored statically in the data model, consuming memory.
* **Measure**: Evaluated dynamically at query time based on visual filters and slicers, consuming no permanent storage.

### Q5. What is a Slicer in Power BI?
**Answer:** A Slicer is an interactive on-canvas visual filter that allows users to filter and slice other dashboard visuals by dimensions like Date, Category, or State.

### Q6. What is a Relationship in Power BI?
**Answer:** A relationship defines how data in two tables is linked based on matching key columns (usually 1-to-many from Dimension to Fact table), controlling how filter context propagates across tables.

### Q7. Why did you use Power BI in this project?
**Answer:** Power BI was used to build an intuitive, interactive executive sales dashboard that allows business stakeholders to monitor KPIs (Sales, Profit, AOV) and slice data across categories, states, and payment methods.

### Q8. How did you calculate Total Sales in DAX?
**Answer:**
```DAX
Total Sales = SUM(fact_sales[sales_amount])
```
It sums the `sales_amount` column from the `fact_sales` table across the active filter context.

### Q9. How did you calculate Total Profit and Profit Margin in DAX?
**Answer:**
```DAX
Total Profit = SUM(fact_sales[profit])
Profit Margin = DIVIDE([Total Profit], [Total Sales], 0)
```
Using the `DIVIDE()` function ensures safe division by zero.

### Q10. Explain your Power BI Dashboard layout.
**Answer:** The dashboard has a top KPI banner displaying 5 cards (`Total Sales`, `Total Profit`, `Total Orders`, `Total Customers`, `Average Order Value`), top slicers (Date, Category, State, Payment), and 6 charts: Monthly Sales Trend, Sales by Category, Top 5 Products, Sales by State, Order Status Breakdown, and Payment Method Share.
