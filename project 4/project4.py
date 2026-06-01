# Project: Sales Performance Dashboard (Data Layer)
# Objective: Master aggregations and grouping to summarize business data like an analyst.


import pandas as pd
import numpy as np


# UPLOAD DATASET


# Load dataset
df = pd.read_csv(r"C:\Users\panka\OneDrive\Desktop\Data science\project 4\superstore.csv", encoding='latin1')

print("First 5 Rows")
print(df.head())

print("\nDataset Info")
print(df.info())

print("\nDataset Shape")
print(df.shape)

# TOTAL SALES AND PROFIT
# BY REGION AND CATEGORY

print("\nTotal Sales and Profit by Region and Category")

sales_profit = df.groupby(
    ['Region', 'Category']
)[['Sales', 'Profit']].sum()

print(sales_profit)

# TOP 3 SUB-CATEGORIES
# IN EACH REGION

print("\nTop 3 Sub-Categories in Each Region")

top_subcategory = (
    df.groupby(['Region', 'Sub-Category'])['Sales']
    .sum()
    .reset_index()
    .sort_values(
        ['Region', 'Sales'],
        ascending=[True, False]
    )
)

top3 = top_subcategory.groupby('Region').head(3)

print(top3)

# PROFIT MARGIN %

print("\nAdding Profit Margin Column")

df['Profit_Margin_%'] = (
    (df['Profit'] / df['Sales']) * 100
)

print(
    df[['Sales','Profit','Profit_Margin_%']]
    .head()
)

# PIVOT TABLE
# AVG SALES BY REGION + SEGMENT

print("\nPivot Table")

pivot = pd.pivot_table(
    df,
    values='Sales',
    index='Region',
    columns='Segment',
    aggfunc='mean'
)

print(pivot)

# FIND MONTHS WITH NEGATIVE PROFIT

print("\nMonths with Negative Profit")

# Convert Order Date
df['Order Date'] = pd.to_datetime(
    df['Order Date']
)

# Extract month
df['Month'] = (
    df['Order Date']
    .dt.strftime('%B')
)

monthly_profit = (
    df.groupby('Month')['Profit']
    .sum()
)

negative_months = (
    monthly_profit[monthly_profit < 0]
)

print(negative_months)


# MULTIPLE AGG FUNCTIONS


print("\nMultiple Aggregations")

agg_report = df.groupby(
    ['Region','Category']
).agg({
    'Sales':['sum','mean','max'],
    'Profit':['sum','mean']
})

print(agg_report)

print("\nProject Completed Successfully!")

