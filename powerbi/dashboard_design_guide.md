# Power BI Dashboard Design Guide

## Dashboard Title: **E-Commerce Sales Analytics Dashboard**

This guide provides step-by-step instructions for assembling the Power BI dashboard using the Gold layer Star Schema created in Microsoft Fabric.

---

## 1. Canvas Configuration & Theme
* **Page Dimensions**: 16:9 Standard (1280 × 720 px or 1920 × 1080 px)
* **Background Color**: Clean light gray (`#F4F6F9`) with pure white card containers (`#FFFFFF`)
* **Accent Color**: Modern Royal Blue (`#2563EB`) and Emerald Green for profit (`#10B981`)
* **Font Family**: Segoe UI / Aptos

---

## 2. Page Wireframe & Layout

```
+----------------------------------------------------------------------------------------------------+
|  [Header] E-Commerce Sales Analytics Dashboard | Microsoft Fabric Direct Lake     [Refresh Date]   |
+----------------------------------------------------------------------------------------------------+
|  [SLICERS BAR]:  [ Date Range (Between) ]  [ Category (All) ]  [ State (All) ]  [ Payment Method ] |
+------------------+------------------+------------------+------------------+------------------------+
|  KPI CARD 1      |  KPI CARD 2      |  KPI CARD 3      |  KPI CARD 4      |  KPI CARD 5            |
|  Total Sales     |  Total Profit    |  Total Orders    |  Total Customers |  Avg Order Value (AOV) |
|  ₹1.90 Cr        |  ₹73.77 L        |  5,000           |  500             |  ₹3,801.05             |
+------------------+------------------+------------------+------------------+------------------------+
|  CHART 1: Monthly Sales Trend       |  CHART 2: Sales & Profit by Category                         |
|  (Line & Clustered Column Chart)    |  (Clustered Bar Chart)                                       |
|  - X: order_date (Year-Month)       |  - Y: category                                               |
|  - Y: Total Sales, Total Profit     |  - X: Total Sales, Total Profit                              |
+-------------------------------------+--------------------------------------------------------------+
|  CHART 3: Top 5 Products by Revenue |  CHART 4: Sales by State   |  CHART 5: Status  |  CHART 6: Pay  |
|  (Horizontal Bar Chart)             |  (Bar / Map Chart)         |  (Donut Chart)    |  (Donut Chart) |
|  - Y: product_name                  |  - Y: state                |  - Delivered: 78% |  - UPI: 44.4%  |
|  - X: Total Sales                   |  - X: Total Sales          |  - Cancelled: 7%  |  - Card: 24.9% |
+-------------------------------------+----------------------------+-------------------+----------------+
```

---

## 3. Visual Configurations

### A. Top Slicers
1. **Date Range**: `fact_sales[order_date]` (Slider / Between style)
2. **Category**: `dim_product[category]` (Dropdown)
3. **State**: `dim_customer[state]` (Dropdown)
4. **Payment Method**: `fact_sales[payment_method]` (Dropdown)

### B. KPI Cards (Top Banner)
* **Card 1**: `[Total Sales]` -> Formatted as Currency in Crores / Lakhs (`₹19.01M`)
* **Card 2**: `[Total Profit]` -> Formatted as Currency (`₹7.38M`)
* **Card 3**: `[Total Orders]` -> Formatted as integer (`5,000`)
* **Card 4**: `[Total Customers]` -> Formatted as integer (`500`)
* **Card 5**: `[Average Order Value]` -> Formatted as Currency (`₹3,801.05`)

### C. Main Visuals
1. **Monthly Sales Trend (Line & Stacked Column)**:
   * **X-Axis**: `fact_sales[order_date]` (Hierarchy: Year & Month)
   * **Column Y-Axis**: `[Total Sales]`
   * **Line Y-Axis**: `[Total Profit]`
   * **Insight**: Reveals revenue growth and seasonality across 2023-2024.

2. **Sales and Profit by Category (Clustered Bar Chart)**:
   * **Y-Axis**: `dim_product[category]`
   * **X-Axis**: `[Total Sales]`, `[Total Profit]`
   * **Insight**: Electronics and Home Appliances lead in revenue; Clothing and Accessories lead in margin % (55.5%).

3. **Top 5 Best-Selling Products (Horizontal Bar Chart)**:
   * **Y-Axis**: `dim_product[product_name]`
   * **X-Axis**: `[Total Sales]`
   * **Filter**: Top N = 5 by `[Total Sales]`
   * **Insight**: 4K LED Smart TV 43" and Robotic Vacuum Cleaner generate the highest individual revenues.

4. **Sales by State (Horizontal Bar Chart / Map)**:
   * **Location / Y-Axis**: `dim_customer[state]`
   * **Values / X-Axis**: `[Total Sales]`
   * **Insight**: Tamil Nadu, Maharashtra, and Uttar Pradesh form the top 3 geographic revenue contributors.

5. **Order Status Distribution (Donut Chart)**:
   * **Legend**: `fact_sales[order_status]`
   * **Values**: `[Total Orders]`
   * **Insight**: 78.1% Delivered, 7.5% Shipped, 7.5% Cancelled, 3.8% Processing, 3.1% Returned.

6. **Sales by Payment Method (Donut Chart / Treemap)**:
   * **Legend**: `fact_sales[payment_method]`
   * **Values**: `[Total Sales]`
   * **Insight**: UPI is the dominant payment channel at 44.4%, followed by Credit Card at 24.9%.

---

## 4. Star Schema Data Model in Power BI

```
+-----------------------------------+
|            dim_customer           |
+-----------------------------------+
| PK  customer_id (VARCHAR)         |
|     customer_name (VARCHAR)       |
|     gender (VARCHAR)              |
|     age (INT)                     |
|     city (VARCHAR)                |
|     state (VARCHAR)               |
|     signup_date (DATE)            |
+-----------------+-----------------+
                  | (1)
                  |
                  | (*)
+-----------------v-----------------+              +-----------------------------+
|             fact_sales            |              |         dim_product         |
+-----------------------------------+              +-----------------------------+
|     order_id (VARCHAR)            |              | PK  product_id (VARCHAR)    |
| FK  customer_id (VARCHAR)         |              |     product_name (VARCHAR)  |
| FK  product_id (VARCHAR) ---------+-(*)-------(1)-+     category (VARCHAR)      |
|     order_date (DATE)             |              |     price (FLOAT)           |
|     quantity (INT)                |              |     cost (FLOAT)            |
|     price (FLOAT)                 |              +-----------------------------+
|     discount (FLOAT)              |
|     sales_amount (FLOAT)          |
|     profit (FLOAT)                |
|     payment_method (VARCHAR)      |
|     order_status (VARCHAR)        |
+-----------------------------------+
```

### Relationship Properties:
* `dim_customer[customer_id]` (1) to `fact_sales[customer_id]` (*): **One-to-Many**, **Single direction filtering** (`dim_customer` filters `fact_sales`).
* `dim_product[product_id]` (1) to `fact_sales[product_id]` (*): **One-to-Many**, **Single direction filtering** (`dim_product` filters `fact_sales`).
