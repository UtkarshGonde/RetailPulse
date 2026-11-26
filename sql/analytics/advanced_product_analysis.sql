-- 1. Product price segmentation

SELECT
    product_name,
    product_price,
    CASE
        WHEN product_price < 20 THEN 'Budget'
        WHEN product_price BETWEEN 20 AND 40 THEN 'Mid-Range'
        ELSE 'Premium'
    END AS price_category
FROM products
ORDER BY product_price DESC;

-- 2. Count products by price category

SELECT
    CASE
        WHEN product_price < 20 THEN 'Budget'
        WHEN product_price BETWEEN 20 AND 40 THEN 'Mid-Range'
        ELSE 'Premium'
    END AS price_category,
    COUNT(*) AS total_products,
    ROUND(AVG(product_price), 2) AS average_price
FROM products
GROUP BY price_category
ORDER BY average_price;

-- 3. Product rating distribution

SELECT
    rating,
    COUNT(*) AS total_products,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS percentage
FROM products
GROUP BY rating
ORDER BY rating DESC;

-- 4. Stock-level segmentation

SELECT
    product_name,
    stock_quantity,
    CASE
        WHEN stock_quantity <= 5 THEN 'Low Stock'
        WHEN stock_quantity BETWEEN 6 AND 15 THEN 'Medium Stock'
        ELSE 'High Stock'
    END AS stock_category
FROM products
ORDER BY stock_quantity ASC;

-- 5. Products priced above average

SELECT
    product_name,
    product_price,
    rating
FROM products
WHERE product_price > (
    SELECT AVG(product_price)
    FROM products
)
ORDER BY product_price DESC;

-- 6. Rank products by price

SELECT
    product_name,
    product_price,
    rating,
    RANK() OVER (
        ORDER BY product_price DESC
    ) AS price_rank
FROM products
ORDER BY price_rank
LIMIT 20;

-- 7. High-priced and highly-rated products

SELECT
    product_name,
    product_price,
    rating,
    CASE
        WHEN product_price >= 40 AND rating >= 4
            THEN 'Premium High-Rated'
        WHEN product_price >= 40 AND rating < 4
            THEN 'Premium Low-Rated'
        WHEN product_price < 40 AND rating >= 4
            THEN 'Affordable High-Rated'
        ELSE 'Affordable Low-Rated'
    END AS product_segment
FROM products
ORDER BY rating DESC, product_price DESC;

