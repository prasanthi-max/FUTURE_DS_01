import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("Superstore.csv",encoding="latin1")
print(df.head())
print("\n======================================")
print("Shape of the Dataset")
print(df.shape)
print("\n======================================")
print("Column Names")
print(df.columns)
print("\n======================================")
print("Information abiut Dataset")
print(df.info())
print("\n======================================")
print("Missing Values")
print(df.isnull().sum())
print("\n======================================")
print("Statistical Summary")
print(df.describe())
print("\n======================================")
print("Duplicate Rows")
print(df.duplicated().sum())
print("\n======================================")
print("Total Sales")
print(df["Sales"].sum())
print("\n======================================")
print("Total Profit")
print(df["Profit"].sum())
print("\n======================================")
print("Sales by Category")
print(df.groupby("Category")["Sales"].sum())
print("\n======================================")
print("Category with Highest Sales")
print(df.groupby("Category")["Sales"].sum().idxmax())
print("\n======================================")
print("Top 10 Best-Selling Products")
top_products=df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)
print(top_products)
print("\n======================================")
print("Sales by Region")
region_sales=df.groupby("Region")["Sales"].sum()
print(region_sales)
print("\n======================================")
print("Region with Highest Sales")
print(df.groupby("Region")["Sales"].sum().idxmax())
print("\n======================================")
print("Creating Sales by Category Chart")
category_sales=df.groupby("Category")["Sales"].sum()
plt.figure(figsize=(8,5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()
print("\n======================================")
print("Creating Sales by Region Pie Chart")
category_sales=df.groupby("Region")["Sales"].sum()
plt.figure(figsize=(7,7))
plt.pie(
    region_sales,labels=region_sales.index,autopct="%1.1f%%",startangle=90
)
plt.title("Sales Distribution by Region")
plt.show()
print("\n==============================")
print("Creating Monthly Sales Trend")

# Convert Order Date to datetime format
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Create Month-Year column
df["Month"] = df["Order Date"].dt.to_period("M")

# Calculate monthly sales
monthly_sales = df.groupby("Month")["Sales"].sum()

# Create line chart
plt.figure(figsize=(12,6))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.grid(True)

plt.tight_layout()

plt.show()
print("\n==============================")
print("Creating Top 10 Products Chart")

top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(12,6))

top_products.plot(kind="bar")

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Product Name")
plt.ylabel("Total Sales")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.show()
