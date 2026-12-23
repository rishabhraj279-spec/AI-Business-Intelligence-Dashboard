import pandas as pd
import matplotlib.pyplot as plt
import os

print("Creating business visualizations...")

# Load cleaned dataset
df = pd.read_csv("data/cleaned_online_retail.csv")

# Create reports folder if needed
os.makedirs("reports", exist_ok=True)

# 1. Top 10 products
products = df.groupby("Description")["Revenue"].sum()
products = products.nlargest(10).sort_values()

plt.figure(figsize=(12, 6))
products.plot(kind="barh")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue")
plt.tight_layout()
plt.savefig("reports/top_products.png")
plt.close()

# 2. Top 10 countries
countries = df.groupby("Country")["Revenue"].sum()
countries = countries.nlargest(10).sort_values()

plt.figure(figsize=(12, 6))
countries.plot(kind="barh")
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue")
plt.tight_layout()
plt.savefig("reports/country_revenue.png")
plt.close()

# 3. Monthly revenue
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
monthly = df.groupby(
    df["InvoiceDate"].dt.to_period("M")
)["Revenue"].sum()

plt.figure(figsize=(12, 6))
monthly.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/monthly_revenue.png")
plt.close()

# 4. Top 10 customers
customers = df.groupby("CustomerID")["Revenue"].sum()
customers = customers.nlargest(10).sort_values()

plt.figure(figsize=(12, 6))
customers.plot(kind="barh")
plt.title("Top 10 Customers by Revenue")
plt.xlabel("Revenue")
plt.tight_layout()
plt.savefig("reports/top_customers.png")
plt.close()

print("All 4 charts created successfully!")
print("Check your reports folder.")