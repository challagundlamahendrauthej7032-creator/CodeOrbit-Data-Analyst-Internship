
import pandas as pd
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "outputs"

# Load analysis results
df = pd.read_csv(OUTPUT_DIR / "cleaned_sales_data.csv")
top = pd.read_csv(OUTPUT_DIR / "top_products.csv")
category = pd.read_csv(OUTPUT_DIR / "category_sales.csv")
region = pd.read_csv(OUTPUT_DIR / "region_sales.csv")
monthly = pd.read_csv(OUTPUT_DIR / "monthly_sales.csv")

# Calculate KPIs
total_sales = df["Sales"].sum()
total_orders = df["Order_ID"].nunique()
avg_order = total_sales / total_orders if total_orders else 0
total_quantity = df["Quantity"].sum()

# Create workbook
wb = Workbook()
ws = wb.active
ws.title = "Sales Dashboard"

# Dashboard title
ws.merge_cells("A1:H1")
ws["A1"] = "CODEORBIT TECH - SALES ANALYTICS DASHBOARD"
ws["A1"].font = Font(size=18, bold=True, color="FFFFFF")
ws["A1"].fill = PatternFill("solid", fgColor="17365D")
ws["A1"].alignment = Alignment(horizontal="center")

# KPI cards
kpis = [
    ("Total Sales", total_sales),
    ("Total Orders", total_orders),
    ("Average Order Value", avg_order),
    ("Quantity Sold", total_quantity)
]

for col, (label, value) in enumerate(kpis, start=1):
    ws.cell(row=3, column=col, value=label)
    ws.cell(row=4, column=col, value=round(value, 2))
    ws.cell(row=3, column=col).font = Font(bold=True, color="FFFFFF")
    ws.cell(row=3, column=col).fill = PatternFill("solid", fgColor="4472C4")
    ws.cell(row=4, column=col).font = Font(size=14, bold=True)
    ws.cell(row=3, column=col).alignment = Alignment(horizontal="center")
    ws.cell(row=4, column=col).alignment = Alignment(horizontal="center")

# Write chart data into separate sheets
def write_data(sheet_name, data, headers):
    sheet = wb.create_sheet(sheet_name)
    sheet.append(headers)
    for row in data.itertuples(index=False, name=None):
        sheet.append(list(row))
    return sheet

product_ws = write_data("Product Data", top, ["Product", "Sales"])
category_ws = write_data("Category Data", category, ["Category", "Sales"])
region_ws = write_data("Region Data", region, ["Region", "Sales"])
monthly_ws = write_data("Monthly Data", monthly, ["Month", "Sales"])

# Chart 1: Top products
chart1 = BarChart()
chart1.title = "Top 10 Products by Sales"
chart1.y_axis.title = "Sales"
chart1.x_axis.title = "Product"
chart1.add_data(Reference(product_ws, min_col=2, min_row=1, max_row=11), titles_from_data=True)
chart1.set_categories(Reference(product_ws, min_col=1, min_row=2, max_row=11))
chart1.height = 8
chart1.width = 15
ws.add_chart(chart1, "A7")

# Chart 2: Category sales
chart2 = BarChart()
chart2.title = "Sales by Category"
chart2.add_data(Reference(category_ws, min_col=2, min_row=1, max_row=5), titles_from_data=True)
chart2.set_categories(Reference(category_ws, min_col=1, min_row=2, max_row=5))
chart2.height = 8
chart2.width = 15
ws.add_chart(chart2, "J7")

# Chart 3: Region sales
chart3 = BarChart()
chart3.title = "Sales by Region"
chart3.add_data(Reference(region_ws, min_col=2, min_row=1, max_row=7), titles_from_data=True)
chart3.set_categories(Reference(region_ws, min_col=1, min_row=2, max_row=7))
chart3.height = 8
chart3.width = 15
ws.add_chart(chart3, "A23")

# Chart 4: Monthly sales trend
chart4 = LineChart()
chart4.title = "Monthly Sales Trend"
chart4.y_axis.title = "Sales"
chart4.x_axis.title = "Month"
chart4.add_data(Reference(monthly_ws, min_col=2, min_row=1, max_row=13), titles_from_data=True)
chart4.set_categories(Reference(monthly_ws, min_col=1, min_row=2, max_row=13))
chart4.height = 8
chart4.width = 15
ws.add_chart(chart4, "J23")

# Format columns
for col in range(1, 15):
    ws.column_dimensions[get_column_letter(col)].width = 18

ws.freeze_panes = "A3"

# Save dashboard
dashboard_file = OUTPUT_DIR / "CodeOrbit_Sales_Dashboard.xlsx"
wb.save(dashboard_file)

print("EXCEL DASHBOARD CREATED SUCCESSFULLY!")
print(f"Dashboard saved at: {dashboard_file}")
