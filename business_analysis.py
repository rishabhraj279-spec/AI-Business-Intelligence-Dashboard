import pandas as pd

print("Loading cleaned retail dataset...")

df = pd.read_csv("data/cleaned_online_retail.csv")

# 1. Top 10 products by revenue
print("\nTOP 10 PRODUCTS BY REVENUE")

products = df.groupby("Description")["Revenue"].sum()
print(products.sort_values(ascending=False).head(10))

# 2. Revenue by country
print("\nTOP 10 COUNTRIES BY REVENUE")

countries = df.groupby("Country")["Revenue"].sum()
print(countries.sort_values(ascending=False).head(10))

# 3. Monthly revenue
print("\nMONTHLY REVENUE")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

monthly = df.groupby(
    df["InvoiceDate"].dt.to_period("M")
)["Revenue"].sum()

print(monthly)

# 4. Top 10 customers
print("\nTOP 10 CUSTOMERS")

customers = df.groupby("CustomerID")["Revenue"].sum()
print(customers.sort_values(ascending=False).head(10))

# 5. Total revenue
print("\nTOTAL REVENUE")

print(round(df["Revenue"].sum(), 2))

print("\nBUSINESS ANALYSIS COMPLETED!")