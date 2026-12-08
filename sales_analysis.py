

import pandas as pd
import numpy as np

# Load dataset
df = pd.read_excel("data/Online Retail.xlsx")

print("Original Dataset Shape:", df.shape)

# 1. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Check duplicate rows
print("\nDuplicate Rows:", df.duplicated().sum())

# 3. Remove duplicate rows
df = df.drop_duplicates()

# 4. Remove rows without CustomerID
df = df.dropna(subset=["CustomerID"])

# 5. Remove cancelled orders
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

# 6. Remove invalid quantities and prices
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

# 7. Create Revenue column
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\nCleaned Dataset Shape:", df.shape)
print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nCleaned Data Preview:")
print(df.head())

# Save cleaned dataset
df.to_csv("data/cleaned_online_retail.csv", index=False)

print("\nData cleaning completed!")
print("Cleaned file saved in data folder.")


# STEP 5: EXPLORATORY DATA ANALYSIS (EDA)

# Load cleaned dataset
df = pd.read_csv("data/cleaned_online_retail.csv")

# Convert InvoiceDate into datetime format
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# 1. Total Revenue
total_revenue = df["Revenue"].sum()
print("\nTotal Revenue:", round(total_revenue, 2))

# 2. Total Orders
total_orders = df["InvoiceNo"].nunique()
print("Total Orders:", total_orders)

# 3. Total Customers
total_customers = df["CustomerID"].nunique()
print("Total Customers:", total_customers)

# 4. Monthly Revenue
df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Revenue"].sum()

print("\nMonthly Revenue:")
print(monthly_sales)

# 5. Top 10 Selling Products
top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Selling Products:")
print(top_products)

# 6. Top 10 Countries by Revenue
top_countries = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Countries by Revenue:")
print(top_countries)

print("\nEDA Completed Successfully!")


# STEP 6: DATA VISUALIZATION

import matplotlib.pyplot as plt
import os

# Create folder for charts
os.makedirs("visualizations", exist_ok=True)

# Reload cleaned data
df = pd.read_csv("data/cleaned_online_retail.csv")
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# 1. Monthly Revenue Chart
df["Month"] = df["InvoiceDate"].dt.to_period("M")
monthly_revenue = df.groupby("Month")["Revenue"].sum()

plt.figure(figsize=(12, 6))
monthly_revenue.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/monthly_revenue.png")
plt.show()

# 2. Top 10 Products Chart
top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Selling Products")
plt.xlabel("Quantity Sold")
plt.tight_layout()
plt.savefig("visualizations/top_products.png")
plt.show()

# 3. Top 10 Countries Chart
top_countries = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
top_countries.sort_values().plot(kind="barh")
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue")
plt.tight_layout()
plt.savefig("visualizations/top_countries.png")
plt.show()

print("All charts created successfully!")


# STEP 7: CREATE SQL DATABASE

import sqlite3

conn = sqlite3.connect("data/ecommerce.db")

df = pd.read_csv("data/cleaned_online_retail.csv")

df.to_sql(
    "online_retail",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("SQL Database created successfully!")


# RELOAD DATA INTO SQLITE DATABASE

import sqlite3
import pandas as pd

df = pd.read_csv("data/cleaned_online_retail.csv")

print("CSV Rows:", len(df))
print("CSV Columns:", df.columns.tolist())

conn = sqlite3.connect("data/ecommerce.db")

df.to_sql(
    "online_retail",
    conn,
    if_exists="replace",
    index=False
)

print("Database Rows:",
      pd.read_sql("SELECT COUNT(*) AS total FROM online_retail", conn))

conn.close()
print("Database updated successfully!")


# STEP 12: BUSINESS INSIGHTS

import pandas as pd

df = pd.read_csv("data/cleaned_online_retail.csv")

# 1. Total Revenue
total_revenue = df["Revenue"].sum()

# 2. Total Orders
total_orders = df["InvoiceNo"].nunique()

# 3. Total Customers
total_customers = df["CustomerID"].nunique()

# 4. Average Order Value
average_order_value = total_revenue / total_orders

# 5. Best Selling Product
best_product = (
    df.groupby("Description")["Quantity"]
    .sum()
    .idxmax()
)

# 6. Highest Revenue Country
best_country = (
    df.groupby("Country")["Revenue"]
    .sum()
    .idxmax()
)

print("\n========== BUSINESS INSIGHTS ==========")

print("Total Revenue:", round(total_revenue, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Average Order Value:", round(average_order_value, 2))
print("Best Selling Product:", best_product)
print("Highest Revenue Country:", best_country)

print("\nBusiness Insights Generated Successfully!")
