import pandas as pd

file_path = "data/raw/books_catalog.csv"

df = pd.read_csv(file_path)

print("\n--- DATASET OVERVIEW ---")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n--- FIRST 5 RECORDS ---")
print(df.head())

print("\n--- COLUMN INFORMATION ---")
print(df.info())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE RECORDS ---")
print("Total duplicates:", df.duplicated().sum())

if "product_url" in df.columns:
    print(
        "Duplicate product URLs:",
        df["product_url"].duplicated().sum()
    )

print("\n--- DATA TYPES ---")
print(df.dtypes)