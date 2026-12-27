
# Sales Data Analysis Using Python

import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv("sales_data.csv")

print("Original Data:")
print(df.head())

# 2. Clean the data
df = df.drop_duplicates()
df = df.dropna()

# Convert Order Date into date format
df["Order Date"] = pd.to_datetime(df["Order Date"])

print("\nCleaned Data:")
print(df.head())

# 3. Total Sales
total_sales = df["Sales"].sum()

print("\nTotal Sales:", total_sales)

# 4. Monthly Sales
df["Month"] = df["Order Date"].dt.month_name()

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# 5. Top Selling Products
top_products = df.groupby("Product")["Quantity"].sum()

top_products = top_products.sort_values(ascending=False)

print("\nTop Selling Products:")
print(top_products)

# 6. Sales by City
city_sales = df.groupby("City")["Sales"].sum()

print("\nSales by City:")
print(city_sales)

# 7. Monthly Sales Graph
monthly_sales.plot(kind="bar", title="Monthly Sales")

plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# 8. Top Products Graph
top_products.plot(kind="bar", title="Top Selling Products")

plt.xlabel("Product")
plt.ylabel("Quantity")
plt.show()

# 9. City Sales Graph
city_sales.plot(kind="bar", title="Sales by City")

plt.xlabel("City")
plt.ylabel("Sales")
plt.show()
