import pandas as pd

df = pd.DataFrame({
    "Date": ["2024-01-05", "2024-01-15", "2024-02-10", "2024-02-25"],
    "Region": ["East", "West", "East", "North"],
    "Product": ["Phone", "Laptop", "Phone", "Tablet"],
    "Sales": [5000, 8000, 6000, 4000],
    "Customer_ID": ["C1", "C2", "C1", "C3"]
})

print(df.head())

print(df.groupby("Region")["Sales"].sum())

print(df.groupby(["Region", "Product"])["Sales"].sum())

print(df.groupby("Region").agg(
    total_sales=("Sales", "sum"),
    avg_sales=("Sales", "mean"),
    transactions=("Sales", "count")
))