-- =============================================================================
-- PROJECT: E-Commerce Sales Analytics using Microsoft Fabric
-- SCRIPT: 01_gold_tables.sql
-- DESCRIPTION:
--   Creates the Gold Layer tables (Star Schema) in Fabric Lakehouse / SQL Analytics Endpoint.
--   Gold Layer represents curated, aggregated, and business-ready data optimized
--   for analytics and reporting in Power BI.
-- =============================================================================

-- =============================================================================
-- 1. DIMENSION TABLE: dim_customer
-- =============================================================================
-- Purpose: Stores customer profile and demographic attributes.
-- Primary Key: customer_id

CREATE OR REPLACE TABLE dim_customer AS
SELECT
    customer_id,
    customer_name,
    gender,
    age,
    city,
    state,
    signup_date
FROM
    silver_customers;

-- =============================================================================
-- 2. DIMENSION TABLE: dim_product
-- =============================================================================
-- Purpose: Stores product details, category, unit price, and unit cost.
-- Primary Key: product_id

CREATE OR REPLACE TABLE dim_product AS
SELECT
    product_id,
    product_name,
    category,
    price,
    cost
FROM
    silver_products;

-- =============================================================================
-- 3. FACT TABLE: fact_sales
-- =============================================================================
-- Purpose: Stores transactional sales metrics and references to dimensions.
-- Grain: One record per individual order.
-- Foreign Keys: customer_id (links to dim_customer), product_id (links to dim_product)
--
-- Business Formulas:
--   sales_amount = quantity * price * (1 - discount)
--   profit       = sales_amount - (quantity * cost)

CREATE OR REPLACE TABLE fact_sales AS
SELECT
    o.order_id,
    o.customer_id,
    o.product_id,
    o.order_date,
    o.quantity,
    p.price,
    o.discount,
    -- Calculate final sales amount after applying discount
    ROUND(o.quantity * p.price * (1.0 - o.discount), 2) AS sales_amount,
    -- Calculate net profit: sales_amount minus total cost of goods sold (COGS)
    ROUND((o.quantity * p.price * (1.0 - o.discount)) - (o.quantity * p.cost), 2) AS profit,
    o.payment_method,
    o.order_status
FROM
    silver_orders o
INNER JOIN
    silver_products p ON o.product_id = p.product_id;

-- =============================================================================
-- 4. VERIFICATION QUERIES
-- =============================================================================
-- Verify row counts and data consistency in Gold layer:

SELECT 'dim_customer' AS table_name, COUNT(*) AS total_rows FROM dim_customer
UNION ALL
SELECT 'dim_product'  AS table_name, COUNT(*) AS total_rows FROM dim_product
UNION ALL
SELECT 'fact_sales'   AS table_name, COUNT(*) AS total_rows FROM fact_sales;
