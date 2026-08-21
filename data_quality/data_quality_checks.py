# ==============================================================================
# PROJECT: E-Commerce Sales Analytics using Microsoft Fabric
# SCRIPT: data_quality_checks.py
# DESCRIPTION:
#   Implements simple, beginner-friendly data quality checks across
#   Customers, Products, and Orders datasets.
# ==============================================================================

import pandas as pd
import sys
import os

def run_data_quality_checks(customers_path, products_path, orders_path):
    print("=" * 65)
    print("          STARTING DATA QUALITY VALIDATION SUITE                ")
    print("=" * 65)

    # Load DataFrames
    df_customers = pd.read_csv(customers_path)
    df_products = pd.read_csv(products_path)
    df_orders = pd.read_csv(orders_path)

    issues_found = 0

    # --------------------------------------------------------------------------
    # CHECK 1: DUPLICATE PRIMARY KEYS
    # --------------------------------------------------------------------------
    print("\n[CHECK 1] Checking for Duplicate Primary Keys...")
    dup_cust = df_customers["customer_id"].duplicated().sum()
    dup_prod = df_products["product_id"].duplicated().sum()
    dup_ord  = df_orders["order_id"].duplicated().sum()

    print(f"  - Duplicate customer_id count : {dup_cust}")
    print(f"  - Duplicate product_id count  : {dup_prod}")
    print(f"  - Duplicate order_id count    : {dup_ord}")

    if dup_cust + dup_prod + dup_ord > 0:
        issues_found += 1
        print("  [FAIL] STATUS: FAILED - Duplicate IDs detected.")
    else:
        print("  [PASS] STATUS: PASSED - All Primary Keys are unique.")

    # --------------------------------------------------------------------------
    # CHECK 2: NULL / MISSING VALUES
    # --------------------------------------------------------------------------
    print("\n[CHECK 2] Checking for Critical NULL Values...")
    null_cust_pk = df_customers["customer_id"].isnull().sum()
    null_prod_pk = df_products["product_id"].isnull().sum()
    null_ord_pk  = df_orders["order_id"].isnull().sum()
    null_ord_cust = df_orders["customer_id"].isnull().sum()
    null_ord_prod = df_orders["product_id"].isnull().sum()

    print(f"  - NULL customer_id in Customers : {null_cust_pk}")
    print(f"  - NULL product_id in Products   : {null_prod_pk}")
    print(f"  - NULL order_id in Orders       : {null_ord_pk}")
    print(f"  - NULL customer_id in Orders    : {null_ord_cust}")
    print(f"  - NULL product_id in Orders     : {null_ord_prod}")

    total_nulls = null_cust_pk + null_prod_pk + null_ord_pk + null_ord_cust + null_ord_prod
    if total_nulls > 0:
        issues_found += 1
        print("  [FAIL] STATUS: FAILED - Critical NULL values detected.")
    else:
        print("  [PASS] STATUS: PASSED - No critical NULL values found.")

    # --------------------------------------------------------------------------
    # CHECK 3: REFERENTIAL INTEGRITY (ORPHAN KEYS)
    # --------------------------------------------------------------------------
    print("\n[CHECK 3] Checking Referential Integrity (Orphan Keys)...")
    valid_customer_ids = set(df_customers["customer_id"])
    valid_product_ids = set(df_products["product_id"])

    orphan_customers = (~df_orders["customer_id"].isin(valid_customer_ids)).sum()
    orphan_products  = (~df_orders["product_id"].isin(valid_product_ids)).sum()

    print(f"  - Orders with invalid customer_id : {orphan_customers}")
    print(f"  - Orders with invalid product_id  : {orphan_products}")

    if orphan_customers + orphan_products > 0:
        issues_found += 1
        print("  [FAIL] STATUS: FAILED - Orphan foreign keys found in Orders table.")
    else:
        print("  [PASS] STATUS: PASSED - All foreign keys match dimension tables.")

    # --------------------------------------------------------------------------
    # CHECK 4: RANGE & VALUE VALIDATION
    # --------------------------------------------------------------------------
    print("\n[CHECK 4] Checking Numerical Ranges and Value Rules...")
    invalid_qty = (df_orders["quantity"] <= 0).sum()
    invalid_price = (df_products["price"] <= 0).sum()
    invalid_cost = (df_products["cost"] <= 0).sum()
    invalid_discount = ((df_orders["discount"] < 0) | (df_orders["discount"] > 1)).sum()
    invalid_age = ((df_customers["age"] < 18) | (df_customers["age"] > 100)).sum()

    print(f"  - Invalid quantity (<= 0)      : {invalid_qty}")
    print(f"  - Invalid product price (<= 0) : {invalid_price}")
    print(f"  - Invalid product cost (<= 0)  : {invalid_cost}")
    print(f"  - Invalid discount (<0 or >1)  : {invalid_discount}")
    print(f"  - Invalid customer age (<18)   : {invalid_age}")

    total_range_errors = invalid_qty + invalid_price + invalid_cost + invalid_discount + invalid_age
    if total_range_errors > 0:
        issues_found += 1
        print("  [FAIL] STATUS: FAILED - Out of range values found.")
    else:
        print("  [PASS] STATUS: PASSED - All numeric values within valid business thresholds.")

    # --------------------------------------------------------------------------
    # SUMMARY
    # --------------------------------------------------------------------------
    print("\n" + "=" * 65)
    print("                    DATA QUALITY SUMMARY REPORT                   ")
    print("=" * 65)
    print(f"Total Datasets Inspected : 3 (Customers, Products, Orders)")
    print(f"Total Records Tested     : {len(df_customers) + len(df_products) + len(df_orders):,}")
    print(f"Total Quality Checks Run : 4")
    print(f"Failed Checks Count      : {issues_found}")
    if issues_found == 0:
        print("Overall Result           : [PASS] - Data is Clean & Production Ready!")
    else:
        print("Overall Result           : [FAIL] - Issues require cleaning!")
    print("=" * 65)

if __name__ == "__main__":
    # Get directory of current script
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(os.path.dirname(current_dir), "data")

    cust_file = os.path.join(data_dir, "customers.csv")
    prod_file = os.path.join(data_dir, "products.csv")
    ord_file  = os.path.join(data_dir, "orders.csv")

    run_data_quality_checks(cust_file, prod_file, ord_file)
