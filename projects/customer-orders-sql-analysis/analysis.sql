-- Customer Orders Analysis
-- Dataset is fictional and intended for SQL practice.

-- 1. Overall order and revenue summary (excluding cancelled orders)
SELECT
    COUNT(*) AS total_orders,
    SUM(quantity * unit_price) AS total_revenue,
    ROUND(AVG(quantity * unit_price), 2) AS average_order_value
FROM orders
WHERE status <> 'Cancelled';

-- 2. Revenue by product category
SELECT
    category,
    SUM(quantity * unit_price) AS revenue
FROM orders
WHERE status <> 'Cancelled'
GROUP BY category
ORDER BY revenue DESC;

-- 3. Top customers by spending
SELECT
    customer_name,
    SUM(quantity * unit_price) AS total_spent
FROM orders
WHERE status <> 'Cancelled'
GROUP BY customer_name
ORDER BY total_spent DESC;

-- 4. Monthly revenue
SELECT
    strftime('%Y-%m', order_date) AS order_month,
    SUM(quantity * unit_price) AS revenue
FROM orders
WHERE status <> 'Cancelled'
GROUP BY strftime('%Y-%m', order_date)
ORDER BY order_month;

-- 5. Pending orders
SELECT order_id, customer_name, order_date, quantity, unit_price
FROM orders
WHERE status = 'Pending'
ORDER BY order_date;
