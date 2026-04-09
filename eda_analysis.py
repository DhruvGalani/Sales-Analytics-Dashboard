# ============================================
# PROJECT : Sales Dashboard EDA
# Dataset: Kaggle Superstore Sales Dataset
# Author: Dhruv Galani | TU Chemnitz
# ============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import FuncFormatter

# --- Step 1: Load Dataset ---
df = pd.read_csv('superstore.csv', encoding='latin-1')
print(df.head())
print(f"Shape: {df.shape}")
print(df.info())
print(df.describe())

# --- Step 2: Basic EDA ---
print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Duplicate Rows ---")
print(df.duplicated().sum())

# --- Step 3: Revenue Analysis ---
total_revenue = df['Sales'].sum()
total_profit  = df['Profit'].sum()
profit_margin = (total_profit / total_revenue) * 100

print(f"\nTotal Revenue : ${total_revenue:,.2f}")
print(f"Total Profit  : ${total_profit:,.2f}")
print(f"Profit Margin : {profit_margin:.2f}%")

# --- Step 4: Category Analysis ---
category_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
print("\n--- Sales by Category ---")
print(category_sales)

# --- Step 5: Region Analysis ---
region_perf = df.groupby('Region').agg({
    'Sales': 'sum',
    'Profit': 'sum',
    'Order ID': 'count'
}).rename(columns={'Order ID': 'Orders'})
print("\n--- Region Performance ---")
print(region_perf)

# --- Step 6: Top 10 Products by Profit ---
top_products = df.groupby('Product Name')['Profit'].sum()\
                 .sort_values(ascending=False).head(10)
print("\n--- Top 10 Products by Profit ---")
print(top_products)

# --- Step 7: Monthly Trend ---
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Month'] = df['Order Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Sales'].sum()
print("\n--- Monthly Revenue (last 6 months) ---")
print(monthly_sales.tail(6))