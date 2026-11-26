
import pandas as pd
from sqlalchemy import text
from src.database.connection import engine
from src.pipeline.logger import logger

file_path = "data/processed/books_catalog_cleaned.csv"

df = pd.read_csv(file_path)

with engine.begin() as connection:
    connection.execute(
        text("TRUNCATE TABLE staging_products")
    )

    df.to_sql(
        name="staging_products",
        con=connection,
        if_exists="append",
        index=False,
        method="multi",
        chunksize=500
    )

    staging_count = connection.execute(
        text("SELECT COUNT(*) FROM staging_products")
    ).scalar()

logger.info("Staging records processed: %s", len(df))
logger.info("Total records currently in staging: %s", staging_count)

print("Data loaded into staging table successfully!")
print("Records processed:", len(df))
print("Total staging records:", staging_count)
