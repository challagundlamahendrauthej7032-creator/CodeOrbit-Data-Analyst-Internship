
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "CodeOrbit_Sales_Dataset.xlsx"
OUTPUT_FILE = BASE_DIR / "outputs" / "cleaned_sales_data.csv"
REPORT_FILE = BASE_DIR / "reports" / "cleaning_report.txt"

# Load dataset
df = pd.read_excel(INPUT_FILE)

initial_rows = len(df)
initial_missing = int(df.isnull().sum().sum())

# Remove duplicate records
duplicates_removed = int(df.duplicated().sum())
df = df.drop_duplicates().copy()

# Clean text columns
text_columns = [
    "Order_ID", "Customer_ID", "Product_ID", "Product",
    "Category", "Region", "Sales_Channel", "Payment_Status"
]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip()

# Standardize text formatting
for col in ["Product", "Category", "Region", "Sales_Channel", "Payment_Status"]:
    df[col] = df[col].str.title()

# Handle missing values
df["Customer_ID"] = df["Customer_ID"].fillna("Unknown")
df["Region"] = df["Region"].fillna("Unknown")
df["Product"] = df["Product"].fillna("Unknown")

# Convert date and numeric columns
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

for col in ["Quantity", "Unit_Price", "Discount", "Sales"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove invalid records
before_validation = len(df)

df = df.dropna(subset=[
    "Order_ID", "Product_ID", "Order_Date",
    "Quantity", "Unit_Price", "Discount"
]).copy()

df = df[
    (df["Quantity"] > 0) &
    (df["Unit_Price"] > 0) &
    (df["Discount"].between(0, 1))
].copy()

invalid_rows_removed = before_validation - len(df)

# Recalculate sales
df["Sales"] = (
    df["Quantity"] * df["Unit_Price"] * (1 - df["Discount"])
).round(2)

# Save cleaned dataset
df.to_csv(OUTPUT_FILE, index=False)

# Create cleaning report
final_rows = len(df)
remaining_missing = int(df.isnull().sum().sum())

report = f"""
DATA CLEANING REPORT
====================

Initial rows: {initial_rows}
Missing values initially: {initial_missing}
Duplicate rows removed: {duplicates_removed}
Invalid rows removed: {invalid_rows_removed}
Final rows: {final_rows}
Missing values remaining: {remaining_missing}

Cleaning operations:
1. Removed duplicate records.
2. Removed extra spaces from text columns.
3. Standardized text formatting.
4. Handled missing Customer_ID, Region and Product values.
5. Converted date and numeric columns.
6. Removed invalid dates, quantities, prices and discounts.
7. Recalculated Sales values.
8. Exported the cleaned dataset.

Output file: outputs/cleaned_sales_data.csv
"""

REPORT_FILE.write_text(report, encoding="utf-8")

print("DATA CLEANING COMPLETED SUCCESSFULLY!")
print(report)
