
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "outputs" / "cleaned_sales_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
REPORT_DIR = BASE_DIR / "reports"

# Load cleaned dataset
df = pd.read_csv(INPUT_FILE)
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Overall sales metrics
total_sales = df["Sales"].sum()
total_orders = df["Order_ID"].nunique()
average_order_value = total_sales / total_orders if total_orders else 0
total_quantity = df["Quantity"].sum()

# Top-selling products by revenue
top_products = (
    df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

# Sales by category
category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

# Sales by region
region_sales = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

# Monthly sales
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("Month")["Sales"]
    .sum()
    .reset_index()
    .sort_values("Month")
)

# Save analysis results
top_products.to_csv(OUTPUT_DIR / "top_products.csv", index=False)
category_sales.to_csv(OUTPUT_DIR / "category_sales.csv", index=False)
region_sales.to_csv(OUTPUT_DIR / "region_sales.csv", index=False)
monthly_sales.to_csv(OUTPUT_DIR / "monthly_sales.csv", index=False)

# Create analysis report
report = f"""
SALES DATA ANALYSIS REPORT
==========================

OVERALL BUSINESS METRICS
------------------------
Total Sales: {total_sales:.2f}
Total Orders: {total_orders}
Average Order Value: {average_order_value:.2f}
Total Quantity Sold: {total_quantity}

TOP 10 PRODUCTS BY REVENUE
--------------------------
{top_products.to_string(index=False)}

SALES BY CATEGORY
-----------------
{category_sales.to_string(index=False)}

SALES BY REGION
---------------
{region_sales.to_string(index=False)}

MONTHLY SALES
-------------
{monthly_sales.to_string(index=False)}
"""

report_path = REPORT_DIR / "sales_analysis_report.txt"
report_path.write_text(report, encoding="utf-8")

print(report)
print("\nSales analysis completed successfully!")
print("Results saved in the outputs folder.")
print("Report saved in the reports folder.")
