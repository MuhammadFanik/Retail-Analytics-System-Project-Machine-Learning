-- Aggregate items before joining orders; never multiply payment and item rows.
WITH totals AS (SELECT order_id,SUM(price) AS amount FROM items GROUP BY order_id),
valid AS (SELECT c.customer_unique_id AS customer, o.order_id,o.order_purchase_timestamp AS purchased,t.amount FROM orders o JOIN customers c ON c.customer_id=o.customer_id JOIN totals t ON t.order_id=o.order_id WHERE o.order_status='delivered' AND o.order_purchase_timestamp < :cutoff AND o.order_delivered_customer_date < :cutoff)
SELECT customer,DATEDIFF(:cutoff,MAX(purchased)) AS recency,COUNT(*) AS frequency,SUM(amount) AS monetary FROM valid GROUP BY customer;
