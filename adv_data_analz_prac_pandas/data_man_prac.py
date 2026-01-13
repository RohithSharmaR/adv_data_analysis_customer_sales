import pandas as pd

customer_df=pd.read_csv("customer_churn.csv")
print(customer_df.head())

sales_df=pd.read_csv("sales_data.csv")
print(sales_df.head())

print(sales_df.info())
print(customer_df.info())

#Group Sales Data by Month & Calculate Monthly Totals
#Extract Month from Date
sales_df["Date"] = pd.to_datetime(sales_df["Date"])
sales_df["Month"] = sales_df["Date"].dt.to_period("M")

print(sales_df.head())

monthly_sales = (
    sales_df
    .groupby("Month")["Price"]
    .sum()
    .reset_index()
)

print(monthly_sales)

#Filter Data Using Multiple Conditions (AND / OR)
#East region AND sales greater than 5000

filtered_and = sales_df[
    (sales_df["Region"] == "East") &
    (sales_df["Price"] > 5000)
]

print(filtered_and)

#Electronics category OR sales above 8000

filtered_or = sales_df[
    (sales_df["Product"] == "Electronics") |
    (sales_df["Price"] > 8000)
]

print(filtered_or)

#Clean & Transform Text Data (String Methods)
#Clean Product Names
sales_df["Product"] = (
    sales_df["Product"]
    .str.strip()
    .str.lower()
)

#Extract Year, Month, Day from Date Column

sales_df["Year"] = sales_df["Date"].dt.year
sales_df["Month_Num"] = sales_df["Date"].dt.month
sales_df["Day"] = sales_df["Date"].dt.day

print(sales_df.head())


'''
#Merge Customer Data with Sales Data
merged_df = pd.merge(
    sales_df,
    customer_df,
    on="CustomerID",
    how="left"
)

print(merged_df.head())

#Validate Merge

print(sales_df.shape)
print(merged_df.shape)
# getting an error because no matching column in both the data Frame 
'''

#Create Pivot Tables for Summary

pivot_region_category = pd.pivot_table(
    sales_df,
    values="Price",
    index="Region",
    columns="Product",
    aggfunc="sum",
    fill_value=0
)

print(pivot_region_category)

pivot_product_month = pd.pivot_table(
    sales_df,
    values="Price",
    index="Product",
    columns="Month",
    aggfunc="sum",
    fill_value=0
)

print(pivot_product_month)


