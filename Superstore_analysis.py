# Superstore Sales Performance Project with MySQL Integration
# Author: K.muralikarthik
# Beginner-friendly, end-to-end

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import mysql.connector

# Step 1: Load Data
file_path = r"C:\Users\kudar\OneDrive\Desktop\End-to-End Sales Performance Analytics and Reporting Dashboard\Superstore.csv"

df = pd.read_csv(file_path, encoding='latin1')


print("First 5 rows of data:")
print(df.head())
print("\nData Info:")
print(df.info())


# Step 2: Data Cleaning

print("\nMissing Values:\n", df.isnull().sum())
df['Sales'].fillna(0, inplace=True)
df['Profit'].fillna(0, inplace=True)
df = df.drop_duplicates()

# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'], infer_datetime_format=True, errors='coerce')



# Step 3: MySQL Integration

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Karthik@583"   
)
cursor = conn.cursor()

# Create database
cursor.execute("CREATE DATABASE IF NOT EXISTS SuperstoreDB")
cursor.execute("USE SuperstoreDB")

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS superstore (
    OrderID VARCHAR(50),
    ProductName VARCHAR(255),
    Category VARCHAR(50),
    SubCategory VARCHAR(50),
    Sales FLOAT,
    Profit FLOAT,
    Region VARCHAR(50),
    OrderDate DATE
)
""")
conn.commit()

# Insert CSV data into MySQL
for i, row in df.iterrows():
    cursor.execute("""
    INSERT INTO superstore (OrderID, ProductName, Category, SubCategory, Sales, Profit, Region, OrderDate)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """, tuple(row[['Order ID','Product Name','Category','Sub-Category','Sales','Profit','Region','Order Date']]))
conn.commit()

print("\nData successfully loaded into MySQL database 'SuperstoreDB', table 'superstore'.")

# Step 4: Basic Analysis
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
print(f"\nTotal Sales: {total_sales}")
print(f"Total Profit: {total_profit}")

sales_by_region = df.groupby('Region')['Sales'].sum()
profit_by_category = df.groupby('Category')['Profit'].sum()
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head()

print("\nSales by Region:\n", sales_by_region)
print("\nProfit by Category:\n", profit_by_category)
print("\nTop 5 Products by Sales:\n", top_products)

# Step 5: Visualizations (Static)
plt.figure(figsize=(6,4))
sns.barplot(x=sales_by_region.index, y=sales_by_region.values)
plt.title('Sales by Region')
plt.ylabel('Sales')
plt.show()

plt.figure(figsize=(6,4))
sns.barplot(x=profit_by_category.index, y=profit_by_category.values)
plt.title('Profit by Category')
plt.ylabel('Profit')
plt.show()

sales_trend = df.groupby('Order Date')['Sales'].sum()
plt.figure(figsize=(10,4))
sales_trend.plot()
plt.title('Sales Trend Over Time')
plt.ylabel('Sales')
plt.show()

# Step 6: Visualizations (Interactive)
fig = px.bar(sales_by_region, x=sales_by_region.index, y=sales_by_region.values,
             title="Interactive Sales by Region", labels={'x':'Region','y':'Sales'})
fig.show()

fig2 = px.bar(profit_by_category, x=profit_by_category.index, y=profit_by_category.values,
              title="Interactive Profit by Category", labels={'x':'Category','y':'Profit'})
fig2.show()

fig3 = px.line(sales_trend, x=sales_trend.index, y=sales_trend.values,
               title="Interactive Sales Trend Over Time", labels={'x':'Date','y':'Sales'})
fig3.show()

# Step 7: Insights Summary
print("\nInsights Summary:")
print(f"- Total Sales: {total_sales}")
print(f"- Total Profit: {total_profit}")
print(f"- Region with highest sales: {sales_by_region.idxmax()}")
print(f"- Category with highest profit: {profit_by_category.idxmax()}")
print(f"- Top-selling product: {top_products.idxmax()}")

# Close MySQL connection
cursor.close()
conn.close()
