# Power BI DAX Measures Reference

This document outlines all DAX (Data Analysis Expressions) measures used in the **E-Commerce Sales Analytics Dashboard**.

All measures are created in the `fact_sales` table (or in a dedicated `_Measures` table for best practices).

---

## 1. Core Financial & Volume Measures

### 1.1 Total Sales
Calculates the total gross revenue generated from all orders after applied discounts.
```DAX
Total Sales = SUM(fact_sales[sales_amount])
```
* **Format**: Currency (`₹ #,##0.00`)
* **Description**: Aggregates the `sales_amount` column from the `fact_sales` table.

---

### 1.2 Total Profit
Calculates the total net profit earned across all transactions.
```DAX
Total Profit = SUM(fact_sales[profit])
```
* **Format**: Currency (`₹ #,##0.00`)
* **Description**: Aggregates the `profit` column (`sales_amount - (quantity * cost)`).

---

### 1.3 Total Orders
Counts the total number of distinct orders placed.
```DAX
Total Orders = DISTINCTCOUNT(fact_sales[order_id])
```
* **Format**: Whole Number (`#,##0`)
* **Description**: Counts unique order IDs to avoid double counting.

---

### 1.4 Total Customers
Counts the total number of unique customers who placed at least one order.
```DAX
Total Customers = DISTINCTCOUNT(fact_sales[customer_id])
```
* **Format**: Whole Number (`#,##0`)
* **Description**: Evaluates customer reach and active user base.

---

### 1.5 Total Units Sold
Calculates the total volume of individual items sold.
```DAX
Total Units Sold = SUM(fact_sales[quantity])
```
* **Format**: Whole Number (`#,##0`)
* **Description**: Sums the `quantity` column.

---

## 2. Average & Performance KPI Measures

### 2.1 Average Order Value (AOV)
Measures the average revenue generated per order.
```DAX
Average Order Value = DIVIDE([Total Sales], [Total Orders], 0)
```
* **Format**: Currency (`₹ #,##0.00`)
* **Description**: Divides `[Total Sales]` by `[Total Orders]`, safely handling division by zero.

---

### 2.2 Profit Margin (%)
Measures the percentage of total sales revenue that turns into profit.
```DAX
Profit Margin = DIVIDE([Total Profit], [Total Sales], 0)
```
* **Format**: Percentage (`0.0%`)
* **Description**: Evaluates profitability efficiency across categories and products.

---

### 2.3 Average Discount (%)
Calculates the mean discount percentage offered across orders.
```DAX
Average Discount = AVERAGE(fact_sales[discount])
```
* **Format**: Percentage (`0.0%`)
* **Description**: Monitors discounting practices.

---

## 3. Order Status & Operational Measures

### 3.1 Delivered Orders
Counts the number of orders successfully delivered to customers.
```DAX
Delivered Orders = 
CALCULATE(
    [Total Orders],
    fact_sales[order_status] = "Delivered"
)
```
* **Format**: Whole Number (`#,##0`)

---

### 3.2 Cancelled Orders
Counts the number of orders cancelled before fulfillment.
```DAX
Cancelled Orders = 
CALCULATE(
    [Total Orders],
    fact_sales[order_status] = "Cancelled"
)
```
* **Format**: Whole Number (`#,##0`)

---

### 3.3 Cancellation Rate (%)
Calculates the proportion of placed orders that were cancelled.
```DAX
Cancellation Rate = DIVIDE([Cancelled Orders], [Total Orders], 0)
```
* **Format**: Percentage (`0.0%`)

---

## 4. Summary Table of Measures

| Measure Name | DAX Expression | Format String | Visual Target |
| :--- | :--- | :--- | :--- |
| **Total Sales** | `SUM(fact_sales[sales_amount])` | `₹ #,##0.00` | KPI Card, Monthly Trend, Category Chart |
| **Total Profit** | `SUM(fact_sales[profit])` | `₹ #,##0.00` | KPI Card, Category Profit Chart |
| **Total Orders** | `DISTINCTCOUNT(fact_sales[order_id])` | `#,##0` | KPI Card, State Table |
| **Total Customers** | `DISTINCTCOUNT(fact_sales[customer_id])` | `#,##0` | KPI Card |
| **Average Order Value** | `DIVIDE([Total Sales], [Total Orders], 0)` | `₹ #,##0.00` | KPI Card |
| **Profit Margin** | `DIVIDE([Total Profit], [Total Sales], 0)` | `0.0%` | Tooltips, Category Matrix |
| **Delivered Orders** | `CALCULATE([Total Orders], fact_sales[order_status] = "Delivered")` | `#,##0` | Order Status Card |
| **Cancellation Rate** | `DIVIDE([Cancelled Orders], [Total Orders], 0)` | `0.0%` | Quality Indicator |
