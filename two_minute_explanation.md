# 2-Minute Project Elevator Pitch (Interview Guide)

> **Interview Tip**: Practice delivering this script clearly and confidently in approximately 2 minutes.

---

## 🎙️ Spoken Script

"Good morning / afternoon! I would like to walk you through my end-to-end Data Engineering project titled **'E-Commerce Sales Analytics using Microsoft Fabric'**.

### 1. Project Overview & Business Problem
The objective of this project was to build a clean, automated analytics pipeline for an e-commerce platform. The business needed clear visibility into revenue trends, product category profitability, geographic sales across Indian states, and customer purchasing patterns to improve sales strategy and fulfillment rates.

### 2. Dataset & Architecture
I worked with three core datasets:
- **Customers**: 500 records with demographic and location attributes.
- **Products**: 50 items across Electronics, Clothing, Home Appliances, Grocery, and Accessories.
- **Orders**: 5,000 realistic transactional orders with Indian Rupee pricing, discounts, and payment methods.

I implemented a **Medallion Architecture** inside **Microsoft Fabric**:
1. **Bronze Layer (Raw)**: Source CSV files were ingested into the **Fabric Lakehouse** using a **Data Pipeline** copy activity.
2. **Silver Layer (Cleaned)**: I authored a **PySpark Notebook** to clean the data. This included dropping duplicate customer and order records, enforcing strict data types, handling null values, standardizing casing, and filtering invalid quantities and negative prices. The cleaned datasets were saved as **Delta Tables** (`silver_customers`, `silver_products`, `silver_orders`).
3. **Gold Layer (Business Star Schema)**: Using the **SQL Analytics Endpoint**, I transformed the Silver tables into a **Star Schema** consisting of two dimension tables (`dim_customer`, `dim_product`) and one central fact table (`fact_sales`). I calculated core business metrics directly in SQL, including `sales_amount` after discount and net `profit`.

### 3. Business Analytics & Power BI
To serve business stakeholders, I developed an interactive **Power BI Sales Dashboard** connected via **Direct Lake Mode**:
- Created core **DAX measures** including `Total Sales`, `Total Profit`, `Total Orders`, `Average Order Value (AOV)`, and `Profit Margin`.
- The dashboard features 5 top KPI cards and 6 analytical visuals: Monthly Revenue Trends, Sales by Category, Top 5 Best-Selling Products, State-wise Heatmap, Order Status breakdown, and Payment Method distribution.

### 4. Key Business Findings & Results
From the pipeline results:
- Total sales reached **₹1.90 Crores** with a total profit of **₹73.77 Lakhs** (38.8% overall margin).
- **Electronics** and **Home Appliances** generated over 75% of total revenue, while **Clothing** and **Accessories** delivered the highest profit margins at **55.5%**.
- **UPI** was the most preferred payment method, accounting for **44.4%** of all transactions.

This project gave me solid, hands-on experience in building modern Lakehouse solutions using Microsoft Fabric, PySpark data cleaning, dimensional modeling, SQL analytics, and Power BI visualization."
