import pandas as pd 
from pathlib import Path

input_path = Path("data/raw/books_catalog.csv")
output_path = Path("data/processed/books_catalog_cleaned.csv")

df = pd.read_csv(input_path)

rating_mapping = {
    "One" : 1,
    "Two" : 2,
    "Three" : 3,
    "Four" : 4,
    "Five" : 5
}

df["product_price"] = (
    df["product_price"].astype(str)
    .str.replace("Â£","",regex=False)
    .str.replace("£","",regex=False)
    .astype(float)
)

df["currency"] = "GBP"

df["rating"] = df["rating"].map(rating_mapping).astype("Int64")

df["availability_status"] = (
    df["availability_status"].str.strip()
    .str.title()
)

df["product_name"] = df["product_name"].str.strip()

df["product_url"] = df["product_url"].str.strip()

df.to_csv(output_path,index=False)

print("Data cleaning completed successfully!")

print(f"\nDataset shape: {df.shape}")

print("\nData types: ")
print(df.dtypes)

print("\nFirst 5 clean records: ")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print(f"\nCleaned file saved at {output_path}")
