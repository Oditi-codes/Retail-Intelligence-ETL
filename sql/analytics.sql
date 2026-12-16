-- 1. Executive business KPIs

SELECT
    COUNT(*) AS total_line_items,
    COUNT(DISTINCT CASE
        WHEN transaction_type = 'Sale'
        THEN invoice_id
    END) AS total_orders,
    COUNT(DISTINCT customer_id) AS unique_customers,
    ROUND(SUM(transaction_value), 2) AS net_value,
    ROUND(SUM(CASE
        WHEN transaction_type = 'Sale'
        THEN transaction_value ELSE 0
    END), 2) AS gross_sales_value
FROM retail_transactions;


-- 2. Monthly transaction value

SELECT
    year_month,
    ROUND(SUM(transaction_value), 2) AS net_value
FROM retail_transactions
GROUP BY year_month
ORDER BY year_month;


-- 3. Top 10 products by sales value

SELECT
    product_id,
    MAX(description) AS product_description,
    SUM(quantity) AS units_sold,
    ROUND(SUM(transaction_value), 2) AS sales_value
FROM retail_transactions
WHERE transaction_type = 'Sale'
GROUP BY product_id
ORDER BY sales_value DESC
LIMIT 10;


-- 4. Country-level performance

SELECT
    country,
    COUNT(DISTINCT invoice_id) AS invoices,
    ROUND(SUM(transaction_value), 2) AS net_value
FROM retail_transactions
GROUP BY country
ORDER BY net_value DESC
LIMIT 10;


-- 5. Month-on-month growth using CTE
-- and window function

WITH monthly AS (
    SELECT
        year_month,
        SUM(transaction_value) AS net_value
    FROM retail_transactions
    GROUP BY year_month
),
growth AS (
    SELECT
        year_month,
        net_value,
        LAG(net_value) OVER (
            ORDER BY year_month
        ) AS previous_month_value
    FROM monthly
)
SELECT
    year_month,
    ROUND(net_value, 2) AS net_value,
    ROUND(previous_month_value, 2) AS previous_month_value,
    ROUND(
        100.0 * (net_value - previous_month_value)
        / NULLIF(previous_month_value, 0),
        2
    ) AS growth_pct
FROM growth;


-- 6. Repeat purchase rate

WITH customer_orders AS (
    SELECT
        customer_id,
        COUNT(DISTINCT invoice_id) AS order_count
    FROM retail_transactions
    WHERE customer_id IS NOT NULL
        AND transaction_type = 'Sale'
    GROUP BY customer_id
)
SELECT
    COUNT(*) AS identified_purchasing_customers,
    SUM(CASE
        WHEN order_count > 1 THEN 1 ELSE 0
    END) AS repeat_customers,
    ROUND(
        100.0 * SUM(CASE
            WHEN order_count > 1 THEN 1 ELSE 0
        END) / NULLIF(COUNT(*), 0),
        2
    ) AS repeat_purchase_rate
FROM customer_orders;