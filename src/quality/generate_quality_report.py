import json
import sys
from datetime import datetime
from pathlib import Path

import pandas as pd

from src.pipeline.run_tracker import save_data_quality_run

# input_path = Path("data/processed/books_catalog_cleaned.csv")
input_path = Path(
    sys.argv[2] if len(sys.argv) > 2
    else "data/processed/books_catalog_cleaned.csv"
)

report_directory = Path("reports")
rejected_directory = Path("data/rejected")

report_directory.mkdir(parents=True, exist_ok=True)
rejected_directory.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(input_path)

checks = pd.DataFrame({
    "missing_values": df.isnull().any(axis=1),
    "duplicate_product_url": df["product_url"].duplicated(keep=False),
    "invalid_price": pd.to_numeric(
        df["product_price"], errors="coerce"
    ).isna() | (pd.to_numeric(
        df["product_price"], errors="coerce"
    ) <= 0),
    "invalid_rating": pd.to_numeric(
        df["rating"], errors="coerce"
    ).isna() | ~df["rating"].between(1, 5),
    "invalid_stock_quantity": pd.to_numeric(
        df["stock_quantity"], errors="coerce"
    ).isna() | (df["stock_quantity"] < 0),
    "invalid_currency": df["currency"].ne("GBP"),
    "invalid_product_url": ~df["product_url"].astype(str).str.startswith("https://")
})

df["failed_checks"] = checks.apply(
    lambda row: ", ".join(row.index[row].tolist()),
    axis=1
)

rejected_df = df[df["failed_checks"] != ""].copy()
valid_records = len(df) - len(rejected_df)

generated_at = datetime.now()
timestamp = generated_at.strftime("%Y%m%d_%H%M%S")

rejected_path = rejected_directory / f"rejected_products_{timestamp}.csv"
report_path = report_directory / f"data_quality_report_{timestamp}.json"

rejected_df.to_csv(rejected_path, index=False)

check_results = []

for check_name in checks.columns:
    failed_count = int(checks[check_name].sum())

    check_results.append({
        "check_name": check_name,
        "failed_records": failed_count,
        "status": "PASS" if failed_count == 0 else "FAIL"
    })

quality_score = (
    valid_records / len(df) * 100
    if len(df) > 0 else 0
)

report = {
    "generated_at": generated_at.isoformat(),
    "source_file": str(input_path),
    "total_records": len(df),
    "valid_records": valid_records,
    "rejected_records": len(rejected_df),
    "data_quality_score": round(quality_score, 2),
    "checks": check_results
}

with open(report_path, "w") as file:
    json.dump(report, file, indent=4)

if len(sys.argv) > 1 and int(sys.argv[1]) > 0:
    pipeline_run_id = int(sys.argv[1])

    save_data_quality_run(pipeline_run_id, report)

    print("Quality results saved to PostgreSQL.")
    print("Pipeline Run ID:", pipeline_run_id)

else:
    print("Manual execution: database tracking skipped.")

print("\n--- DATA QUALITY REPORT ---")
print("Total records:", len(df))
print("Valid records:", valid_records)
print("Rejected records:", len(rejected_df))
print("Data quality score:", f"{quality_score:.2f}%")

print("\nReport saved:", report_path)
print("Rejected records saved:", rejected_path)