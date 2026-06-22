import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("=" * 60)
print("REAL WORLD RETAIL DATA PROJECT")
print("=" * 60)

# -------------------------------------------------
# RETAIL SALES DATASET
# -------------------------------------------------

data = {
    "Product": [
        "Laptop", "Mobile", "Tablet", "Headphones",
        "Laptop", "Mobile", "Tablet", "Headphones",
        "Laptop", "Mobile"
    ],

    "Region": [
        "North", "South", "East", "West",
        "North", "South", "East", "West",
        "North", "South"
    ],

    "Sales": [
        50000, 25000, 18000, 5000,
        52000, 27000, 19000, 5500,
        51000, 26000
    ],

    "Profit": [
        10000, 5000, 4000, 1000,
        11000, 5500, 4200, 1200,
        10500, 5300
    ]
}

df = pd.DataFrame(data)

print("\nDATASET")
print(df)

# -------------------------------------------------
# BASIC ANALYSIS
# -------------------------------------------------

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

print("\nTOTAL SALES:", total_sales)
print("TOTAL PROFIT:", total_profit)

# -------------------------------------------------
# PRODUCT WISE SALES
# -------------------------------------------------

product_sales = df.groupby("Product")["Sales"].sum()

print("\nPRODUCT SALES")
print(product_sales)

# -------------------------------------------------
# REGION WISE SALES
# -------------------------------------------------

region_sales = df.groupby("Region")["Sales"].sum()

print("\nREGION SALES")
print(region_sales)

# -------------------------------------------------
# VISUALIZATION 1
# PRODUCT SALES
# -------------------------------------------------

plt.figure(figsize=(7,5))

product_sales.plot(kind="bar")

plt.title("Product Wise Sales")

plt.ylabel("Sales")

plt.savefig("product_sales_analysis.png")

plt.show()

# -------------------------------------------------
# VISUALIZATION 2
# REGION SALES
# -------------------------------------------------

plt.figure(figsize=(7,5))

region_sales.plot(kind="pie", autopct="%1.1f%%")

plt.title("Region Wise Sales")

plt.ylabel("")

plt.savefig("region_sales_analysis.png")

plt.show()

# -------------------------------------------------
# VISUALIZATION 3
# SALES VS PROFIT
# -------------------------------------------------

plt.figure(figsize=(7,5))

sns.scatterplot(
    x="Sales",
    y="Profit",
    data=df,
    s=120
)

plt.title("Sales vs Profit")

plt.savefig("sales_profit_relationship.png")

plt.show()

# -------------------------------------------------
# VISUALIZATION 4
# PROFIT DISTRIBUTION
# -------------------------------------------------

plt.figure(figsize=(7,5))

sns.histplot(
    df["Profit"],
    bins=5,
    kde=True
)

plt.title("Profit Distribution")

plt.savefig("profit_distribution.png")

plt.show()

# -------------------------------------------------
# SAVE DATASET
# -------------------------------------------------

df.to_csv(
    "retail_dataset.csv",
    index=False
)

# -------------------------------------------------
# REPORT
# -------------------------------------------------

report = f"""
REAL WORLD RETAIL DATA PROJECT REPORT

Total Sales: {total_sales}

Total Profit: {total_profit}

Key Findings:

1. Laptop generated the highest revenue.

2. North and South regions contributed
significantly to sales.

3. Sales and Profit show a positive relationship.

4. Retail data analysis helps businesses
identify profitable products and regions.

Conclusion:

The project demonstrates how data analysis
can support business decision-making
using real-world retail data.
"""

with open(
    "retail_project_report.txt",
    "w"
) as file:

    file.write(report)

print("\nFILES GENERATED")
print("1. retail_dataset.csv")
print("2. retail_project_report.txt")
print("3. product_sales_analysis.png")
print("4. region_sales_analysis.png")
print("5. sales_profit_relationship.png")
print("6. profit_distribution.png")

print("\nPROJECT COMPLETED SUCCESSFULLY!")