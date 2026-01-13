import pandas as pd

df = pd.DataFrame({
    "Date": ["2024-01-05", "2024-01-15", "2024-02-10", "2024-02-25"],
    "Region": ["East", "West", "East", "North"],
    "Product": ["Phone", "Laptop", "Phone", "Tablet"],
    "Sales": [5000, 8000, 6000, 4000],
    "Customer_ID": ["C1", "C2", "C1", "C3"]
})

df["Date"] = pd.to_datetime(df["Date"])
print( df["Date"].dt.year)
print( df["Date"].dt.month)
print( df["Date"].dt.day)
print( df["Date"].dt.day_name())

df["Month"] = df["Date"].dt.to_period("M")
print(df.groupby("Month")["Sales"].sum())

