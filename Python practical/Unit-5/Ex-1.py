
import pandas as pd
import numpy as np

# Step 1: Create sales data with 18 transactions
data = {
    "Order_ID": range(101, 119),
    "Date": [
        "2026-01-01", "2026-01-02", "2026-01-03",
        "2026-01-04", "2026-01-05", "2026-01-06",
        "2026-01-07", "2026-01-08", "2026-01-09",
        "2026-01-10", "2026-01-11", "2026-01-12",
        "2026-01-13", "2026-01-14", "2026-01-15",
        "2026-01-16", "2026-01-17", "2026-01-18"
    ],
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East",
        "West", "North", "South"
    ],
    "Category": [
        "Electronics", "Clothing", "Furniture", "Electronics",
        "Clothing", "Furniture", "Electronics", "Clothing",
        "Furniture", "Electronics", "Clothing", "Furniture",
        "Electronics", "Clothing", "Furniture", "Electronics",
        "Clothing", "Furniture"
    ],
    "Product": [
        "Laptop", "Shirt", "Table", "Mobile", "Jeans",
        "Chair", "Tablet", "Jacket", "Sofa", "Laptop",
        "Shirt", "Table", "Mobile", "Jeans", "Chair",
        "Tablet", "Jacket", "Sofa"
    ],
    "Units_Sold": [
        5, 10, 3, np.nan, 8, 4, 6, 12, 2,
        7, np.nan, 5, 9, 6, 3, 8, 11, 4
    ],
    "Unit_Price": [
        50000, 1200, 15000, 30000, np.nan, 8000,
        25000, 2000, 40000, 50000, 1200, 15000,
        np.nan, 2500, 8000, 25000, 2000, 40000
    ]
}

df = pd.DataFrame(data)

# Step 2: Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("ORIGINAL DATA:")
print(df)

# Step 3: Remove duplicate rows
df = df.drop_duplicates()

print("\nAFTER REMOVING DUPLICATES:")
print(df)

# Step 4: Handle missing values
# Numerical columns: Fill with median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Categorical columns: Fill with mode
df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

df["Product"] = df["Product"].fillna(
    df["Product"].mode()[0]
)

# Step 5: Convert Date into datetime format
df["Date"] = pd.to_datetime(df["Date"])

# Step 6: Calculate Total Sales using Series arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

# Series multiplication uses index alignment
df["Total_Sales"] = units.mul(price)

print("\nCLEANED DATA WITH TOTAL SALES:")
print(df)

# Step 7: Filtering using loc
print("\nNORTH REGION SALES:")
print(df.loc[df["Region"] == "North"])

# Step 8: Indexing using iloc
print("\nFIRST FIVE ROWS:")
print(df.iloc[0:5])

# Step 9: Grouping by Region
print("\nREGION-WISE SUMMARY:")
region_summary = df.groupby("Region").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Price=("Unit_Price", "mean"),
    Total_Revenue=("Total_Sales", "sum"),
    Order_Count=("Order_ID", "count")
)
print(region_summary)

# Step 10: Grouping by Category
print("\nCATEGORY-WISE SUMMARY:")
category_summary = df.groupby("Category").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Total_Revenue=("Total_Sales", "sum"),
    Order_Count=("Order_ID", "count")
)
print(category_summary)

# Step 11: Statistical description
print("\nSTATISTICAL DESCRIPTION:")
print(df.describe())

# Step 12: Check remaining missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Step 13: Save cleaned data
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned sales data saved successfully!")
