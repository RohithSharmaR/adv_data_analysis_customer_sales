import pandas as pd

customers_df = pd.DataFrame({
    "Customer_ID": ["C001", "C002", "C003", "C004", "C005"],
    "Customer_Name": ["Alice", "Bob", "Charlie", "Daisy", "Evan"],
    "City": ["New York", "London", "San Francisco", "Berlin", "Mumbai"],
    "Customer_Type": ["Regular", "Premium", "Regular", "Premium", "Regular"]
})

sales_df = pd.DataFrame({
    "Order_ID": ["O101", "O102", "O103", "O104", "O105", "O106"],
    "Customer_ID": ["C001", "C002", "C001", "C003", "C006", "C004"],
    "Product": ["Phone", "Laptop", "Tablet", "Phone", "Laptop", "Smartwatch"],
    "Sales_Amount": [5000, 8000, 3000, 6000, 9000, 4000],
    "Order_Date": [
        "2024-01-05",
        "2024-01-15",
        "2024-02-10",
        "2024-02-20",
        "2024-02-25",
        "2024-03-05"
    ]
})

sales_df["Order_Date"] = pd.to_datetime(sales_df["Order_Date"])

products_df = pd.DataFrame({
    "Product": ["Phone", "Laptop", "Tablet", "Smartwatch"],
    "Category": ["Electronics", "Electronics", "Electronics", "Wearable"],
    "Unit_Price": [25000, 60000, 20000, 15000]
})

inner_join = pd.merge(
    sales_df,
    customers_df,
    on="Customer_ID",
    how="inner"
)
print(inner_join)


left_join = pd.merge(
    sales_df,
    customers_df,
    on="Customer_ID",
    how="left"
)

print(left_join)

right_join = pd.merge(
    sales_df,
    customers_df,
    on="Customer_ID",
    how="right"
)
print(right_join)

outer_join = pd.merge(
    sales_df,
    customers_df,
    on="Customer_ID",
    how="outer"
)
print(outer_join)

