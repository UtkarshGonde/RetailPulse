import pandas as pd
from pathlib import Path

file_path = Path("data/processed/books_catalog_cleaned.csv")

df = pd.read_csv(file_path)

checks ={
    "No missing values" : bool(df.isnull().sum().sum() == 0),
    "No duplocate product URLs: " : bool(df["product_url"].is_unique),
    "Prices are positive" : (df["product_price"] > 0).all(),
    "Rating between 1 to 5 " : (df["rating"].between(1,5)).all(),
    "Stcok quantity are non-negative" : (df["stock_quantity"] >= 0).all(),
    "Currency is GBP " : (df["currency"] == "GBP").all(),
    "Valid Product URLs" : df["product_url"].str.startswith("https://").all()
}

print("\n--- DATA QUALITY REPORT ---")

for check, result in checks.items():
    print(f"{check}: {'PASS' if result else 'FAIL'}")

print("\nTotal checks:", len(checks))
print("Passed:", sum(checks.values()))
print("Failed:", len(checks) - sum(checks.values()))

if not all(checks.values()):
    raise ValueError("Data quality validation failed!")

print("\nAll data quality checks passed!")