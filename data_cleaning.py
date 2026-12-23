import pandas as pd

print("Starting data cleaning...")

# Load original dataset
df = pd.read_csv(
    "data/online_retail.csv",
    encoding="latin1"
)

print("Original records:", len(df))

# Remove missing customer IDs and descriptions
df = df.dropna(subset=["CustomerID", "Description"])

# Remove cancelled invoices
df = df[
    ~df["InvoiceNo"].astype(str).str.startswith("C")
]

# Remove invalid quantities and prices
df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
]

# Convert invoice date
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Save cleaned dataset
df.to_csv(
    "data/cleaned_online_retail.csv",
    index=False
)

print("\nData cleaning completed!")
print("Cleaned records:", len(df))
print("Total revenue:", round(df["Revenue"].sum(), 2))
print("Cleaned dataset saved successfully!")