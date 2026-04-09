# ============================================
# data_cleaning.py — Clean the raw dataset
# ============================================

import pandas as pd
import numpy as np

def load_and_clean(filepath):
    df = pd.read_csv(filepath, encoding='latin-1')
    
    # 1. Convert date columns
    df['Order Date']  = pd.to_datetime(df['Order Date'],  dayfirst=True)
    df['Ship Date']    = pd.to_datetime(df['Ship Date'],    dayfirst=True)
    
    # 2. Add derived columns
    df['Year']         = df['Order Date'].dt.year
    df['Month']        = df['Order Date'].dt.month
    df['Quarter']      = df['Order Date'].dt.quarter
    df['Shipping Days'] = (df['Ship Date'] - df['Order Date']).dt.days
    df['Profit Margin'] = (df['Profit'] / df['Sales']) * 100
    
    # 3. Remove duplicates
    before = len(df)
    df = df.drop_duplicates()
    print(f"Removed {before - len(df)} duplicates")
    
    # 4. Handle missing values
    df['Postal Code'] = df['Postal Code'].fillna(0).astype(int)
    
    # 5. Fix negative profit outliers
    q1 = df['Profit'].quantile(0.01)
    q99 = df['Profit'].quantile(0.99)
    df_clean = df[(df['Profit'] >= q1) & (df['Profit'] <= q99)]
    
    print(f"Clean dataset shape: {df_clean.shape}")
    return df_clean

# Run cleaning
df_clean = load_and_clean('superstore.csv')
df_clean.to_csv('superstore_clean.csv', index=False)
print("Saved: superstore_clean.csv")