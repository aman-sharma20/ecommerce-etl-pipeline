-- Run these queries in PostgreSQL after the pipeline has loaded the tables.
-- 1. Total number of orders
SELECT COUNT(*) AS total_orders
FROM olist_orders_dataset;

-- 2. Order status distribution
SELECT order_status, COUNT(*) AS order_count
FROM olist_orders_dataset
GROUP BY order_status
ORDER BY order_count DESC;

-- 3. Total revenue from payments
SELECT ROUND(SUM(payment_value)::numeric, 2) AS total_payment_value
FROM olist_order_payments_dataset;

-- 4. Payment type distribution
SELECT payment_type, COUNT(*) AS payment_count
FROM olist_order_payments_dataset
GROUP BY payment_type
ORDER BY payment_count DESC;

-- 5. Top 10 product categories by number of order items
SELECT p.product_category_name, COUNT(*) AS items_sold
FROM olist_order_items_dataset oi
JOIN olist_products_dataset p
  ON oi.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY items_sold DESC
LIMIT 10;
