CREATE TABLE IF NOT EXISTS retail_sales (
    sale_id INTEGER,
    product TEXT,
    category TEXT,
    quantity INTEGER,
    price REAL
);

DELETE FROM retail_sales;

INSERT INTO retail_sales VALUES
(1, 'Laptop', 'Electronics', 2, 50000),
(2, 'Phone', 'Electronics', 5, 20000),
(3, 'Chair', 'Furniture', 4, 3000),
(4, 'Desk', 'Furniture', 2, 8000),
(5, 'Headphones', 'Electronics', 3, 2000);

.headers on
.mode column

SELECT * FROM retail_sales;

SELECT category,
       SUM(quantity) AS total_quantity,
       SUM(quantity * price) AS total_revenue
FROM retail_sales
GROUP BY category;
