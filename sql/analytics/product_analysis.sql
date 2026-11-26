-- 1. Total No of Products 
SELECT COUNT(*) total_products
FROM products;

-- 2. Average, Minimun and Maximum Products price
SELECT
    ROUND(AVG(product_price),2) avg_price,
    MAX(product_price) max_price,
    MIN(product_price) min_price
FROM products;

-- 3. Top 10 most expnsive product
SELECT
    product_name,
    product_price,
    rating
FROM products
ORDER BY product_price DESC
LIMIT 10;

-- 4. Top 10 Highest Rated Products
SELECT
    product_name,
    product_price,
    rating
FROM products
ORDER BY rating DESC
LIMIT 10;

-- 5. Product availability distribution
SELECT
    availability_status,
    COUNT(*) AS total_products
FROM products
GROUP BY availability_status
ORDER BY total_products DESC;


-- 6. Products with low stock
SELECT
    product_name,
    stock_quantity
FROM products
WHERE stock_quantity <= 5
ORDER BY stock_quantity ASC;



