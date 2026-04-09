# ============================================
# visualization.py — All charts using Matplotlib + Seaborn
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('superstore_clean.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'])

sns.set_theme(style='darkgrid', palette='muted')
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle('Superstore Sales Analysis — Dhruv Galani', fontsize=16, fontweight='bold')

# Chart 1: Monthly Revenue Trend
monthly = df.groupby(df['Order Date'].dt.to_period('M'))['Sales'].sum()
axes[0,0].plot(monthly.astype(str), monthly.values, color='#6c63ff', linewidth=2)
axes[0,0].fill_between(range(len(monthly)), monthly.values, alpha=0.2, color='#6c63ff')
axes[0,0].set_title('Monthly Revenue Trend')
axes[0,0].set_xticks([])

# Chart 2: Sales by Category (Pie)
cat_sales = df.groupby('Category')['Sales'].sum()
axes[0,1].pie(cat_sales, labels=cat_sales.index, autopct='%1.1f%%',
             colors=['#6c63ff','#43e97b','#ff6584'], startangle=90)
axes[0,1].set_title('Sales by Category')

# Chart 3: Region Bar Chart
region_data = df.groupby('Region')['Sales'].sum().sort_values()
axes[0,2].barh(region_data.index, region_data.values, color='#f7971e')
axes[0,2].set_title('Revenue by Region')

# Chart 4: Profit by Sub-Category
sub_profit = df.groupby('Sub-Category')['Profit'].sum().sort_values()
colors = ['#ff6584' if v < 0 else '#43e97b' for v in sub_profit]
axes[1,0].barh(sub_profit.index, sub_profit.values, color=colors)
axes[1,0].set_title('Profit by Sub-Category')
axes[1,0].axvline(0, color='white', linewidth=0.8)

# Chart 5: Discount vs Profit scatter
axes[1,1].scatter(df['Discount'], df['Profit'], alpha=0.3, color='#6c63ff', s=10)
axes[1,1].set_title('Discount vs Profit')
axes[1,1].set_xlabel('Discount')
axes[1,1].set_ylabel('Profit')

# Chart 6: Segment Breakdown
seg = df.groupby('Segment')['Sales'].sum()
axes[1,2].bar(seg.index, seg.values, color=['#6c63ff','#43e97b','#f7971e'])
axes[1,2].set_title('Sales by Segment')

plt.tight_layout()
plt.savefig('sales_dashboard.png', dpi=150, bbox_inches='tight')
plt.show()
print("Chart saved: sales_dashboard.png")