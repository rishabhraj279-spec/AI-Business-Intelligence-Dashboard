import pandas as pd

# Load retail dataset
print("Loading sales dataset...")

df = pd.read_csv(
    "data/online_retail.csv",
    encoding="latin1"
)

# Display first five records
print("\nFirst 5 Records:")
print(df.head())

# Dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# Column information
print("\nColumn Names:")
print(df.columns.tolist())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDataset loaded successfully!")