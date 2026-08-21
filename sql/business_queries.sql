-- =============================================================================
-- PROJECT: E-Commerce Sales Analytics using Microsoft Fabric
-- SCRIPT: 02_business_queries.sql
-- DESCRIPTION:
--   Beginner to Intermediate SQL queries for answering core business questions
--   and validating KPIs against the Gold Star Schema tables.
-- =============================================================================

-- =============================================================================
-- QUERY 1: TOTAL SALES (INR)
-- Business Question: What is the total gross revenue generated from all orders?
-- =============================================================================
SELECT 
    ROUND(SUM(sales_amount), 2) AS total_sales_inr
FROM 
    fact_sales;

-- =============================================================================
-- QUERY 2: TOTAL PROFIT (INR)
-- Business Question: What is the total net profit earned across all transactions?
-- =============================================================================
SELECT 
    ROUND(SUM(profit), 2) AS total_profit_inr
FROM 
    fact_sales;

-- =============================================================================
-- QUERY 3: TOTAL ORDERS
-- Business Question: How many distinct orders were placed in total?
-- =============================================================================
SELECT 
    COUNT(DISTINCT order_id) AS total_orders
FROM 
    fact_sales;

-- =============================================================================
-- QUERY 4: TOTAL UNIQUE CUSTOMERS
-- Business Question: How many distinct customers have placed at least one order?
-- =============================================================================
SELECT 
    COUNT(DISTINCT customer_id) AS total_active_customers
FROM 
    fact_sales;

-- =============================================================================
-- QUERY 5: TOP 5 BEST SELLING PRODUCTS BY REVENUE
-- Business Question: Which top 5 products generate the highest sales revenue?
-- =============================================================================
SELECT 
    p.product_name,
    p.category,
    SUM(f.quantity) AS total_units_sold,
    ROUND(SUM(f.sales_amount), 2) AS total_revenue_inr,
    ROUND(SUM(f.profit), 2) AS total_profit_inr
FROM 
    fact_sales f
JOIN 
    dim_product p ON f.product_id = p.product_id
GROUP BY 
    p.product_name,
    p.category
ORDER BY 
    total_revenue_inr DESC
LIMIT 5;

-- =============================================================================
-- QUERY 6: SALES AND PROFIT BY PRODUCT CATEGORY
-- Business Question: How do revenue, profit, and profit margin vary across categories?
-- =============================================================================
SELECT 
    p.category,
    COUNT(DISTINCT f.order_id) AS total_orders,
    SUM(f.quantity) AS total_units_sold,
    ROUND(SUM(f.sales_amount), 2) AS total_sales_inr,
    ROUND(SUM(f.profit), 2) AS total_profit_inr,
    ROUND((SUM(f.profit) / SUM(f.sales_amount)) * 100, 2) AS profit_margin_pct
FROM 
    fact_sales f
JOIN 
    dim_product p ON f.product_id = p.product_id
GROUP BY 
    p.category
ORDER BY 
    total_sales_inr DESC;

-- =============================================================================
-- QUERY 7: SALES BY STATE (GEOGRAPHIC ANALYSIS)
-- Business Question: Which Indian states generate the most revenue?
-- =============================================================================
SELECT 
    c.state,
    COUNT(DISTINCT c.customer_id) AS unique_customers,
    COUNT(f.order_id) AS total_orders,
    ROUND(SUM(f.sales_amount), 2) AS total_sales_inr,
    ROUND(SUM(f.profit), 2) AS total_profit_inr
FROM 
    fact_sales f
JOIN 
    dim_customer c ON f.customer_id = c.customer_id
GROUP BY 
    c.state
ORDER BY 
    total_sales_inr DESC;

-- =============================================================================
-- QUERY 8: MONTHLY SALES TREND
-- Business Question: How has revenue evolved on a month-by-month basis?
-- =============================================================================
SELECT 
    SUBSTRING(CAST(order_date AS VARCHAR), 1, 7) AS year_month,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales_amount), 2) AS monthly_sales_inr,
    ROUND(SUM(profit), 2) AS monthly_profit_inr
FROM 
    fact_sales
GROUP BY 
    SUBSTRING(CAST(order_date AS VARCHAR), 1, 7)
ORDER BY 
    year_month ASC;

-- =============================================================================
-- QUERY 9: SALES BY PAYMENT METHOD
-- Business Question: Which payment methods are most popular and profitable?
-- =============================================================================
SELECT 
    payment_method,
    COUNT(order_id) AS total_transactions,
    ROUND(SUM(sales_amount), 2) AS total_sales_inr,
    ROUND(AVG(sales_amount), 2) AS avg_transaction_value_inr,
    ROUND((COUNT(order_id) * 100.0 / (SELECT COUNT(*) FROM fact_sales)), 2) AS transaction_share_pct
FROM 
    fact_sales
GROUP BY 
    payment_method
ORDER BY 
    total_sales_inr DESC;

-- =============================================================================
-- QUERY 10: ORDER STATUS BREAKDOWN (COMPLETED VS CANCELLED VS RETURNED)
-- Business Question: What percentage of orders are delivered vs cancelled/returned?
-- =============================================================================
SELECT 
    order_status,
    COUNT(order_id) AS total_orders,
    ROUND(SUM(sales_amount), 2) AS total_value_inr,
    ROUND(COUNT(order_id) * 100.0 / (SELECT COUNT(*) FROM fact_sales), 2) AS percentage_of_total
FROM 
    fact_sales
GROUP BY 
    order_status
ORDER BY 
    total_orders DESC;

-- =============================================================================
-- BONUS: SIMPLE CTE EXAMPLES (INTERVIEW-FRIENDLY)
-- =============================================================================

-- CTE Example 1: High Value Customers (Spent more than INR 50,000)
WITH CustomerSpending AS (
    SELECT 
        c.customer_id,
        c.customer_name,
        c.city,
        c.state,
        COUNT(f.order_id) AS total_orders_placed,
        ROUND(SUM(f.sales_amount), 2) AS lifetime_spending
    FROM 
        fact_sales f
    JOIN 
        dim_customer c ON f.customer_id = c.customer_id
    GROUP BY 
        c.customer_id,
        c.customer_name,
        c.city,
        c.state
)
SELECT 
    customer_id,
    customer_name,
    city,
    state,
    total_orders_placed,
    lifetime_spending
FROM 
    CustomerSpending
WHERE 
    lifetime_spending >= 50000
ORDER BY 
    lifetime_spending DESC;

-- CTE Example 2: Category Average Order Value (AOV) Comparison
WITH CategoryMetrics AS (
    SELECT 
        p.category,
        COUNT(DISTINCT f.order_id) AS order_count,
        SUM(f.sales_amount) AS revenue
    FROM 
        fact_sales f
    JOIN 
        dim_product p ON f.product_id = p.product_id
    GROUP BY 
        p.category
)
SELECT 
    category,
    order_count,
    ROUND(revenue, 2) AS total_revenue,
    ROUND(revenue / order_count, 2) AS average_order_value
FROM 
    CategoryMetrics
ORDER BY 
    average_order_value DESC;
