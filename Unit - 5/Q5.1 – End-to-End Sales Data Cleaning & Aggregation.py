
# Name: Sohom Sarkar
# Roll Number: RU-25-11440
# Unit: 5
# Question Number: Q5.1

import pandas as pd
import numpy as np

# Step 1: Create sales dataset
data = {
    "Transaction_ID": list(range(1, 16)),
    "Product": [
        "Laptop", "Mobile", "Keyboard", "Mouse", "Laptop",
        "Mobile", "Keyboard", "Mouse", "Laptop", "Mobile",
        "Keyboard", "Mouse", "Laptop", "Mobile", "Keyboard"
    ],
    "Category": [
        "Electronics", "Electronics", "Accessories",
        "Accessories", "Electronics", "Electronics",
        "Accessories", "Accessories", "Electronics",
        "Electronics", "Accessories", "Accessories",
        "Electronics", "Electronics", "Accessories"
    ],
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],
    "Quantity": [
        2, 3, 5, 4, np.nan,
        2, 6, 3, 1, 4,
        5, 2, 3, 2, 4
    ],
    "Unit_Price": [
        50000, 15000, 800, 500, 50000,
        15000, 800, np.nan, 50000, 15000,
        800, 500, 50000, 15000, 800
    ]
}

df = pd.DataFrame(data)

# Step 2: Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("ORIGINAL DATA")
print(df)

# Step 3: Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Step 4: Remove duplicate rows
df.drop_duplicates(inplace=True)

print("\nAFTER REMOVING DUPLICATES")
print(df)

# Step 5: Fill missing numeric values using median
df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Step 6: Fill missing categorical values using mode
df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

# Step 7: Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

print("\nCLEANED DATA")
print(df)

# Step 8: Demonstrate loc
print("\nUSING LOC")
print(df.loc[0:4, ["Product", "Total_Sales"]])

# Step 9: Demonstrate iloc
print("\nUSING ILOC")
print(df.iloc[0:5, 0:4])

# Step 10: GroupBy aggregation
print("\nREGION-WISE SALES")
region_sales = df.groupby("Region").agg(
    Total_Revenue=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Transactions=("Transaction_ID", "count")
)

print(region_sales)

print("\nCATEGORY-WISE SALES")
category_sales = df.groupby("Category").agg(
    Total_Revenue=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Transactions=("Transaction_ID", "count")
)

print(category_sales)

# Step 11: Statistical description
print("\nSTATISTICAL DESCRIPTION")
print(df.describe())

# Step 12: Save output files
df.to_csv("cleaned_sales.csv", index=False)
region_sales.to_csv("region_sales.csv")
category_sales.to_csv("category_sales.csv")

print("\nAll output files saved successfully!")
