
from sqlalchemy import text
from src.database.connection import engine
from src.pipeline.logger import logger

merge_query = text("""
    MERGE INTO products AS t
    USING staging_products AS s
    ON t.product_url = s.product_url

    WHEN MATCHED AND (
        t.product_name IS DISTINCT FROM s.product_name
        OR t.product_price IS DISTINCT FROM s.product_price
        OR t.currency IS DISTINCT FROM s.currency
        OR t.availability_status IS DISTINCT FROM s.availability_status
        OR t.stock_quantity IS DISTINCT FROM s.stock_quantity
        OR t.rating IS DISTINCT FROM s.rating
    )
    THEN UPDATE SET
        product_name = s.product_name,
        product_price = s.product_price,
        currency = s.currency,
        availability_status = s.availability_status,
        stock_quantity = s.stock_quantity,
        rating = s.rating

    WHEN NOT MATCHED THEN
        INSERT (
            product_name,
            product_price,
            currency,
            availability_status,
            stock_quantity,
            rating,
            product_url
        )
        VALUES (
            s.product_name,
            s.product_price,
            s.currency,
            s.availability_status,
            s.stock_quantity,
            s.rating,
            s.product_url
        );
""")

with engine.begin() as connection:
    result = connection.execute(merge_query)

    affected_rows = result.rowcount

    total_products = connection.execute(
        text("SELECT COUNT(*) FROM products")
    ).scalar()

logger.info("Records inserted or updated: %s", affected_rows)
logger.info("Total products in database: %s", total_products)

print("Incremental merge completed successfully!")
print("Records inserted or updated:", affected_rows)
print("Total products in database:", total_products)
