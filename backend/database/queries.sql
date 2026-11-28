-- SELECT
SELECT *
FROM products;

SELECT name
FROM products
WHERE price >= 150000;

SELECT name, price
FROM products
ORDER BY price DESC;

SELECT name, price
FROM products
ORDER BY price DESC
LIMIT 3;

SELECT name, price
FROM products
WHERE price >= 100000
ORDER BY price DESC
LIMIT 3;

SELECT p.name AS product_name, c.name AS category_name
FROM products p
JOIN categories c
ON c.id = p.category_id;

SELECT p.name AS product_name, c.name AS category_name
FROM products p
JOIN categories c
ON c.id = p.category_id
WHERE c.name = 'Electronics';

SELECT COUNT(id) AS total_products
FROM products;

SELECT c.name AS category_name, COUNT(p.id) AS total_products
FROM products p
JOIN categories c
ON c.id = p.category_id
GROUP BY c.name;

SELECT c.name AS category_name, COUNT(p.id) AS total_products
FROM products p
JOIN categories c
ON c.id = p.category_id
GROUP BY c.name
HAVING COUNT(p.id) > 1;

SELECT u.name AS user_name, o.id AS order_id, o.status AS order_status
FROM orders o
JOIN users u
ON u.id = o.user_id;

SELECT u.name AS user_name, o.id AS order_id, o.status AS order_status
FROM orders o
JOIN users u
ON u.id = o.user_id
WHERE o.status = 'delivered'
ORDER BY o.ordered_at DESC;

SELECT SUM(total_price) AS grand_total
FROM orders;

SELECT u.name AS user_name, SUM(o.total_price) AS total_order_user
FROM users u
JOIN orders o
ON o.user_id = u.id
GROUP BY u.name;

SELECT name, price
FROM products
WHERE price > (
    SELECT AVG(price)
    FROM products
);

-- UPDATE
UPDATE products
SET price = 175000
WHERE name = 'Wireless Mouse'
RETURNING *;

SELECT * FROM order_items;

-- DELETE
DELETE FROM orders
WHERE status = 'cancelled'
RETURNING *;

SELECT * FROM orders;