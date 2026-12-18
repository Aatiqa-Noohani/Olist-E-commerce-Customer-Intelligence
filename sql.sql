-- Create Olist Business Analysis Database

CREATE DATABASE olist_business_analysis;

-- Select the database

USE olist_business_analysis;

-- Verify database

SHOW DATABASES;
show tables;
select*from customers;

-- Check selected database

SELECT DATABASE();
SHOW VARIABLES LIKE 'local_infile';
SET GLOBAL local_infile = 1;

USE olist_business_analysis;

SELECT COUNT(*) AS total_customers
FROM customers;
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT customer_id) AS unique_customer_ids
FROM customers;

describe customers;

USE olist_business_analysis;

TRUNCATE TABLE customers;

LOAD DATA LOCAL INFILE
'C:/Users/USER/OneDrive/Desktop/strea/ecomerce project/cleaned dataset/customers.csv'
INTO TABLE customers
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(customer_id,
 customer_unique_id,
 customer_zip_code_prefix,
 customer_city,
 customer_state);
 

USE olist_business_analysis;

CREATE TABLE orders (
    order_id TEXT,
    customer_id TEXT,
    order_status TEXT,
    order_purchase_timestamp TEXT,
    order_approved_at TEXT,
    order_delivered_carrier_date TEXT,
    order_delivered_customer_date TEXT,
    order_estimated_delivery_date TEXT
);

SHOW TABLES;
LOAD DATA LOCAL INFILE
'C:/Users/USER/OneDrive/Desktop/strea/ecomerce project/cleaned dataset/orders.csv'
INTO TABLE orders
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
 order_id,
 customer_id,
 order_status,
 order_purchase_timestamp,
 order_approved_at,
 order_delivered_carrier_date,
 order_delivered_customer_date,
 order_estimated_delivery_date
);

SELECT COUNT(*) AS total_orders
FROM orders;

USE olist_business_analysis;

CREATE TABLE order_items (
    order_id TEXT,
    order_item_id INT,
    product_id TEXT,
    seller_id TEXT,
    shipping_limit_date TEXT,
    price DECIMAL(10,2),
    freight_value DECIMAL(10,2)
);

LOAD DATA LOCAL INFILE
'C:/Users/USER/OneDrive/Desktop/strea/ecomerce project/cleaned dataset/order_items.csv'
INTO TABLE order_items
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    order_id,
    order_item_id,
    product_id,
    seller_id,
    shipping_limit_date,
    price,
    freight_value
);
DESCRIBE order_items;

SELECT COUNT(*) AS total_order_items
FROM order_items;


USE olist_business_analysis;

CREATE TABLE order_payments (
    order_id TEXT,
    payment_sequential INT,
    payment_type TEXT,
    payment_installments INT,
    payment_value DECIMAL(10,2)
);

DESCRIBE order_payments;
show tables;
SELECT COUNT(*) AS total_payments
FROM order_payments;

SELECT 'customers' AS table_name, COUNT(*) AS total_rows FROM customers
UNION ALL
SELECT 'customers (1)', COUNT(*) FROM `customers (1)`
UNION ALL
SELECT 'orders', COUNT(*) FROM orders
UNION ALL
SELECT 'orders (1)', COUNT(*) FROM `orders (1)`
UNION ALL
SELECT 'order_items', COUNT(*) FROM order_items
UNION ALL
SELECT 'order_payments', COUNT(*) FROM order_payments;

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT customer_id) AS unique_customer_ids,
    COUNT(DISTINCT customer_unique_id) AS unique_customers
FROM customers;

SELECT
    customer_id,
    COUNT(*) AS occurrences
FROM customers
GROUP BY customer_id
HAVING COUNT(*) > 1
LIMIT 10;

SELECT
    occurrences,
    COUNT(*) AS customer_id_count
FROM (
    SELECT
        customer_id,
        COUNT(*) AS occurrences
    FROM customers
    GROUP BY customer_id
) AS duplicate_check
GROUP BY occurrences;

USE olist_business_analysis;

TRUNCATE TABLE customers;

LOAD DATA LOCAL INFILE
'C:\Users\USER\OneDrive\Desktop\strea\ecomerce project\cleaned dataset/customers.csv'
INTO TABLE customers
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state
);

SET GLOBAL local_infile = 1;

SHOW GLOBAL VARIABLES LIKE 'local_infile';

SHOW GLOBAL VARIABLES LIKE 'local_infile';
SHOW SESSION VARIABLES LIKE 'local_infile';

LOAD DATA LOCAL INFILE
'C:/Users/USER/OneDrive/Desktop/strea/ecomerce project/cleaned dataset/customers.csv'
INTO TABLE customers
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    customer_id,
    customer_unique_id,
    customer_zip_code_prefix,
    customer_city,
    customer_state
);

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT customer_id) AS unique_customer_ids
FROM customers;

SHOW TABLES LIKE 'order_payments';

DESCRIBE order_payments;

SELECT COUNT(*) AS total_payments
FROM order_payments;

LOAD DATA LOCAL INFILE
'C:/Users/USER/OneDrive/Desktop/strea/ecomerce project/cleaned dataset/order_payments.csv'
INTO TABLE order_payments
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    order_id,
    payment_sequential,
    payment_type,
    payment_installments,
    payment_value
);


USE olist_business_analysis;

CREATE TABLE order_reviews (
    review_id TEXT,
    order_id TEXT,
    review_score INT,
    review_comment_title TEXT,
    review_comment_message TEXT,
    review_creation_date TEXT,
    review_answer_timestamp TEXT
);

DESCRIBE order_reviews;

LOAD DATA LOCAL INFILE
'C:/Users/USER/OneDrive/Desktop/strea/ecomerce project/cleaned dataset/order_reviews.csv'
INTO TABLE order_reviews
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    review_id,
    order_id,
    review_score,
    review_comment_title,
    review_comment_message,
    review_creation_date,
    review_answer_timestamp
);

SELECT COUNT(*) AS total_rows
FROM order_reviews;

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT review_id) AS unique_review_ids,
    COUNT(*) - COUNT(DISTINCT review_id) AS duplicate_id_count
FROM order_reviews;
SELECT COUNT(DISTINCT review_id) AS unique_review_ids
FROM order_reviews;
SELECT COUNT(*) - COUNT(DISTINCT review_id) AS duplicate_id_count
FROM order_reviews;

SELECT review_id, COUNT(*) AS occurrences
FROM order_reviews
GROUP BY review_id
HAVING COUNT(*) > 1
ORDER BY occurrences DESC;

CREATE TABLE order_reviews_check LIKE order_reviews;

LOAD DATA LOCAL INFILE
'C:/Users/USER/OneDrive/Desktop/strea/ecomerce project/cleaned dataset/order_reviews.csv'
INTO TABLE order_reviews_check
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    review_id,
    order_id,
    review_score,
    review_comment_title,
    review_comment_message,
    review_creation_date,
    review_answer_timestamp
);

SHOW WARNINGS;

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT review_id) AS unique_review_ids
FROM order_reviews_check;

TRUNCATE TABLE order_reviews_check;


LOAD DATA LOCAL INFILE
'C:/Users/USER/OneDrive/Desktop/strea/ecomerce project/cleaned dataset/order_reviews.csv'
INTO TABLE order_reviews_check
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS
(
    review_id,
    order_id,
    review_score,
    review_comment_title,
    review_comment_message,
    review_creation_date,
    review_answer_timestamp
);

TRUNCATE TABLE order_reviews_check;

LOAD DATA LOCAL INFILE
'C:/Users/USER/OneDrive/Desktop/strea/ecomerce project/cleaned dataset/order_reviews_mysql.csv'
INTO TABLE order_reviews_check
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
ESCAPED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    review_id,
    order_id,
    review_score,
    review_comment_title,
    review_comment_message,
    review_creation_date,
    review_answer_timestamp
);

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT review_id) AS unique_review_ids
FROM order_reviews_check;

LOAD DATA LOCAL INFILE
'C:/Users/USER/Downloads/order_reviews_mysql_v2.csv'
INTO TABLE order_reviews_check
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
ESCAPED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    review_id,
    order_id,
    review_score,
    review_comment_title,
    review_comment_message,
    review_creation_date,
    review_answer_timestamp
);
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT review_id) AS unique_review_ids
FROM order_reviews_check;
TRUNCATE TABLE order_reviews_check;

LOAD DATA LOCAL INFILE
'"C:/Users/USER/Downloads/order_reviews_mysql.tsv"'
INTO TABLE order_reviews_check
FIELDS TERMINATED BY '\t'
OPTIONALLY ENCLOSED BY '"'
ESCAPED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(
    review_id,
    order_id,
    review_score,
    review_comment_title,
    review_comment_message,
    review_creation_date,
    review_answer_timestamp
);

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT review_id) AS unique_review_ids
FROM order_reviews_check;

USE olist_business_analysis;

SELECT DATABASE();

SELECT COUNT(*) AS staging_rows
FROM order_reviews_check;

SHOW SESSION VARIABLES LIKE 'local_infile';




/*
===============================================================================
OLIST E-COMMERCE BUSINESS ANALYSIS
MySQL 8.0+ | Read-only analysis script | Reviews table intentionally excluded
===============================================================================

HOW TO USE
1. Open MySQL Workbench and connect to your MySQL server.
2. Open this file: File > Open SQL Script.
3. Confirm the database name below is correct.
4. Run the script SECTION BY SECTION (select a section, then click the
   lightning bolt). Do not run the entire file before checking table names.
5. First run SECTION 0. If any table is missing, skip only the sections that
   depend on that table until it is imported.
6. This script does NOT DROP, TRUNCATE, UPDATE, DELETE, or alter your data.

EXPECTED TABLES (standard Olist names)
customers, orders, order_items, order_payments, products, sellers,
product_category, geolocation

IMPORTANT
- order_reviews is deliberately not used.
- Date columns in your current tables may be TEXT. Queries below convert
  common Olist date strings using STR_TO_DATE.
- Run on MySQL 8.0+ for CTEs and window functions.
- If your category table has a different name, replace product_category
  with its actual name in the category section.
===============================================================================
*/

USE olist_business_analysis;

-- ============================================================================
-- SECTION 0: DATABASE AND TABLE CHECKS
-- HOW TO READ RESULTS:
-- * selected_database should be: olist_business_analysis.
-- * SHOW TABLES lists tables that currently exist in this database.
-- * Row-count output shows how many records are loaded in each table.
-- * A missing table means its dependent analysis section cannot run yet.
-- Run this first. Check that each table exists before running later sections.
-- ============================================================================
SELECT DATABASE() AS selected_database;
SHOW TABLES;

-- Row counts for the four tables already used in your workflow.
SELECT 'customers' AS table_name, COUNT(*) AS total_rows FROM customers
UNION ALL
SELECT 'orders', COUNT(*) FROM orders
UNION ALL
SELECT 'order_items', COUNT(*) FROM order_items
UNION ALL
SELECT 'order_payments', COUNT(*) FROM order_payments;

-- Check the remaining table names individually. Error means that table
-- does not exist yet; skip its dependent section.
SHOW TABLES LIKE 'products';
SHOW TABLES LIKE 'sellers';
SHOW TABLES LIKE 'product_category';
SHOW TABLES LIKE 'geolocation';

-- ============================================================================
-- SECTION 1: CUSTOMER DATA QUALITY
-- HOW TO READ RESULTS:
-- * total_customer_records = number of rows in customers.
-- * unique_customer_ids should normally match the number of distinct
--   customer_id values; duplicate_customer_id_rows should ideally be 0.
-- * unique_real_customers counts customer_unique_id values. This can be
--   lower than customer_id because one real customer can have multiple
--   customer_id records in the Olist dataset.
-- * Missing-value counts identify fields that may need data-quality handling.
-- * State/city rankings show where the largest customer populations are.
-- Requires: customers
-- ============================================================================
SELECT
    COUNT(*) AS total_customer_records,
    COUNT(DISTINCT customer_id) AS unique_customer_ids,
    COUNT(DISTINCT customer_unique_id) AS unique_real_customers,
    COUNT(*) - COUNT(DISTINCT customer_id) AS duplicate_customer_id_rows
FROM customers;

SELECT
    SUM(customer_id IS NULL OR TRIM(customer_id) = '') AS missing_customer_id,
    SUM(customer_unique_id IS NULL OR TRIM(customer_unique_id) = '') AS missing_unique_id,
    SUM(customer_city IS NULL OR TRIM(customer_city) = '') AS missing_city,
    SUM(customer_state IS NULL OR TRIM(customer_state) = '') AS missing_state
FROM customers;

-- Customers by state
SELECT customer_state, COUNT(DISTINCT customer_unique_id) AS customers
FROM customers
GROUP BY customer_state
ORDER BY customers DESC;

-- Top 15 customer cities
SELECT customer_city, customer_state,
       COUNT(DISTINCT customer_unique_id) AS customers
FROM customers
GROUP BY customer_city, customer_state
ORDER BY customers DESC
LIMIT 15;

-- ============================================================================
-- SECTION 2: ORDERS DATA QUALITY AND ORDER STATUS
-- HOW TO READ RESULTS:
-- * total_orders is the number of order rows; unique_order_ids counts distinct
--   orders. A difference indicates repeated order_id values.
-- * order_status counts show the distribution of order lifecycle statuses.
-- * pct_of_orders is each status's share of all rows and should total about 100%.
-- * Missing purchase dates or customer IDs should be investigated before
--   time-trend or customer-join analysis.
-- Requires: orders
-- ============================================================================
SELECT
    COUNT(*) AS total_orders,
    COUNT(DISTINCT order_id) AS unique_order_ids,
    COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_order_id_rows
FROM orders;

SELECT
    order_status,
    COUNT(*) AS order_count,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM orders), 2) AS pct_of_orders
FROM orders
GROUP BY order_status
ORDER BY order_count DESC;

SELECT
    SUM(order_purchase_timestamp IS NULL OR TRIM(order_purchase_timestamp) = '') AS missing_purchase_dates,
    SUM(customer_id IS NULL OR TRIM(customer_id) = '') AS missing_customer_ids
FROM orders;

-- ============================================================================
-- SECTION 3: ORDER ITEMS AND REVENUE
-- HOW TO READ RESULTS:
-- * product_revenue is SUM(price), excluding freight.
-- * total_freight is SUM(freight_value); item_plus_freight_value combines both.
-- * average_item_price is the average price per order-item row, not per order.
-- * Negative or null price/freight counts flag records for investigation.
-- * Monthly output helps identify seasonality and unusual/incomplete months.
-- * Revenue is calculated from order_items; it is not the same measure as
--   payment_value in the payments table.
-- Requires: order_items
-- Revenue here means item value (SUM(price)); freight is reported separately.
-- ============================================================================
SELECT
    COUNT(*) AS total_order_item_rows,
    COUNT(DISTINCT order_id) AS orders_with_items,
    COUNT(DISTINCT product_id) AS distinct_products,
    COUNT(DISTINCT seller_id) AS distinct_sellers,
    ROUND(SUM(price), 2) AS product_revenue,
    ROUND(SUM(freight_value), 2) AS total_freight,
    ROUND(SUM(price + freight_value), 2) AS item_plus_freight_value,
    ROUND(AVG(price), 2) AS average_item_price
FROM order_items;

SELECT
    MIN(price) AS min_item_price,
    MAX(price) AS max_item_price,
    SUM(price < 0) AS negative_price_rows,
    SUM(price IS NULL) AS null_price_rows,
    SUM(freight_value < 0) AS negative_freight_rows
FROM order_items;

-- Monthly product revenue (joined to purchase month)
SELECT
    DATE_FORMAT(STR_TO_DATE(o.order_purchase_timestamp, '%Y-%m-%d %H:%i:%s'), '%Y-%m') AS order_month,
    COUNT(DISTINCT o.order_id) AS orders,
    ROUND(SUM(oi.price), 2) AS product_revenue,
    ROUND(SUM(oi.freight_value), 2) AS freight_revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE STR_TO_DATE(o.order_purchase_timestamp, '%Y-%m-%d %H:%i:%s') IS NOT NULL
GROUP BY order_month
ORDER BY order_month;

-- ============================================================================
-- SECTION 4: PAYMENTS AND ORDER VALUE
-- HOW TO READ RESULTS:
-- * total_payment_value is the sum of payment_value across payment records.
-- * payment_type output compares payment methods by record count, order count,
--   and payment value. Percentage shares should total about 100%.
-- * Installment output shows how payment value is distributed by installment
--   count.
-- * payment_by_order first sums multiple payment records for each order;
--   average_payment_per_order is therefore an order-level average.
-- * Do not add payment value to product revenue: they describe overlapping
--   parts of the same sales activity and adding them would double-count.
-- Requires: orders, order_payments, order_items
-- Payment value is a payment measure; item revenue is a separate measure.
-- Do not add them together (that would double-count the same commerce flow).
-- ============================================================================
SELECT
    COUNT(*) AS payment_records,
    COUNT(DISTINCT order_id) AS orders_with_payment,
    ROUND(SUM(payment_value), 2) AS total_payment_value,
    ROUND(AVG(payment_value), 2) AS average_payment_record_value
FROM order_payments;

SELECT
    payment_type,
    COUNT(*) AS payment_records,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(payment_value), 2) AS payment_value,
    ROUND(100.0 * SUM(payment_value) /
          NULLIF((SELECT SUM(payment_value) FROM order_payments), 0), 2) AS pct_payment_value
FROM order_payments
GROUP BY payment_type
ORDER BY payment_value DESC;

SELECT
    payment_installments,
    COUNT(*) AS payment_records,
    ROUND(SUM(payment_value), 2) AS payment_value
FROM order_payments
GROUP BY payment_installments
ORDER BY payment_installments;

-- Average payment per order: aggregate payments to one row per order first.
WITH payment_by_order AS (
    SELECT order_id, SUM(payment_value) AS order_payment
    FROM order_payments
    GROUP BY order_id
)
SELECT
    COUNT(*) AS paid_orders,
    ROUND(AVG(order_payment), 2) AS average_payment_per_order,
    ROUND(MIN(order_payment), 2) AS minimum_order_payment,
    ROUND(MAX(order_payment), 2) AS maximum_order_payment
FROM payment_by_order;

-- ============================================================================
-- SECTION 5: CUSTOMER PURCHASE BEHAVIOUR
-- HOW TO READ RESULTS:
-- * customers_with_orders counts distinct customer_unique_id values with orders.
-- * one_time_customers purchased once; repeat_customers purchased more than once.
-- * repeat_customer_pct is the percentage of purchasing customers who returned.
-- * Top-customer item_spend uses item prices only and excludes freight.
-- * This analysis uses customer_unique_id to combine multiple customer_id
--   records belonging to the same real customer.
-- Requires: customers, orders, order_items
-- customer_unique_id identifies a customer across customer_id records.
-- ============================================================================
WITH customer_orders AS (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS order_count
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    GROUP BY c.customer_unique_id
)
SELECT
    COUNT(*) AS customers_with_orders,
    SUM(order_count = 1) AS one_time_customers,
    SUM(order_count > 1) AS repeat_customers,
    ROUND(100.0 * SUM(order_count > 1) / NULLIF(COUNT(*), 0), 2) AS repeat_customer_pct,
    ROUND(AVG(order_count), 2) AS average_orders_per_customer,
    MAX(order_count) AS maximum_orders_by_customer
FROM customer_orders;

-- Top 20 customers by total item spend
SELECT
    c.customer_unique_id,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(oi.price), 2) AS item_spend
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY c.customer_unique_id
ORDER BY item_spend DESC
LIMIT 20;

-- ============================================================================
-- SECTION 6: RFM SEGMENTATION
-- HOW TO READ RESULTS:
-- * Recency = days since the customer's latest purchase, measured against the
--   latest purchase date present in this dataset (not today's date).
-- * Frequency = distinct number of orders; Monetary = sum of item prices.
-- * NTILE(5) creates relative quintile scores. These are dataset-relative,
--   not fixed industry benchmarks.
-- * Top Customers and Loyal Customers are higher-value groups under these
--   rules; At Risk and Lost / Inactive are groups to investigate.
-- * Review segment sizes and average spend before proposing business actions.
-- Requires: customers, orders, order_items
-- R = days since most recent purchase in the dataset.
-- F = number of distinct orders. M = sum of item prices.
-- Scores are relative quintiles within this dataset, not business-defined
-- thresholds. MySQL 8.0+ required.
-- ============================================================================
WITH customer_rfm AS (
    SELECT
        c.customer_unique_id,
        DATEDIFF(
            (SELECT MAX(STR_TO_DATE(order_purchase_timestamp, '%Y-%m-%d %H:%i:%s'))
             FROM orders),
            MAX(STR_TO_DATE(o.order_purchase_timestamp, '%Y-%m-%d %H:%i:%s'))
        ) AS recency_days,
        COUNT(DISTINCT o.order_id) AS frequency,
        SUM(oi.price) AS monetary
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE STR_TO_DATE(o.order_purchase_timestamp, '%Y-%m-%d %H:%i:%s') IS NOT NULL
    GROUP BY c.customer_unique_id
),
rfm_scores AS (
    SELECT *,
        NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency ASC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary ASC) AS m_score
    FROM customer_rfm
)
SELECT
    CASE
        WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4 THEN 'Top Customers'
        WHEN f_score >= 4 AND m_score >= 3 THEN 'Loyal Customers'
        WHEN r_score >= 4 AND f_score <= 2 THEN 'Recent Customers'
        WHEN r_score <= 2 AND f_score >= 3 THEN 'At Risk'
        WHEN r_score <= 2 AND f_score <= 2 THEN 'Lost / Inactive'
        ELSE 'Regular Customers'
    END AS customer_segment,
    COUNT(*) AS customers,
    ROUND(AVG(monetary), 2) AS average_customer_item_spend,
    ROUND(AVG(frequency), 2) AS average_orders
FROM rfm_scores
GROUP BY customer_segment
ORDER BY customers DESC;

-- ============================================================================
-- SECTION 7: PRODUCT PERFORMANCE
-- HOW TO READ RESULTS:
-- * The first output ranks individual products by item-price revenue.
-- * item_rows is the number of order-item records for a product, not necessarily
--   unique physical units if the source represents item lines.
-- * The second output aggregates performance by product category.
-- * High revenue does not automatically mean high profit: product costs are
--   not included in this dataset query.
-- Requires: products, order_items
-- ============================================================================
SELECT
    p.product_id,
    p.product_category_name,
    COUNT(DISTINCT oi.order_id) AS orders,
    COUNT(*) AS item_rows,
    ROUND(SUM(oi.price), 2) AS product_revenue,
    ROUND(AVG(oi.price), 2) AS average_selling_price
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_category_name
ORDER BY product_revenue DESC
LIMIT 20;

SELECT
    p.product_category_name,
    COUNT(DISTINCT oi.order_id) AS orders,
    COUNT(*) AS item_rows,
    ROUND(SUM(oi.price), 2) AS product_revenue,
    ROUND(AVG(oi.price), 2) AS average_item_price
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_category_name
ORDER BY product_revenue DESC
LIMIT 20;

-- ============================================================================
-- SECTION 8: SELLER PERFORMANCE
-- HOW TO READ RESULTS:
-- * Seller-level orders counts distinct orders containing that seller's items.
-- * product_revenue is item-price revenue attributed to the seller.
-- * Freight is shown separately and should not be treated as seller profit.
-- * State-level output compares seller coverage and orders by seller location.
-- Requires: sellers, order_items
-- ============================================================================
SELECT
    s.seller_id,
    s.seller_city,
    s.seller_state,
    COUNT(DISTINCT oi.order_id) AS orders,
    COUNT(*) AS item_rows,
    ROUND(SUM(oi.price), 2) AS product_revenue,
    ROUND(SUM(oi.freight_value), 2) AS freight_value
FROM sellers s
JOIN order_items oi ON s.seller_id = oi.seller_id
GROUP BY s.seller_id, s.seller_city, s.seller_state
ORDER BY product_revenue DESC
LIMIT 20;

SELECT
    seller_state,
    COUNT(DISTINCT seller_id) AS sellers,
    COUNT(DISTINCT order_id) AS orders
FROM sellers
JOIN order_items USING (seller_id)
GROUP BY seller_state
ORDER BY orders DESC;

-- ============================================================================
-- SECTION 9: DELIVERY PERFORMANCE
-- HOW TO READ RESULTS:
-- * average_days_early_vs_estimate is estimated date minus actual delivery date.
--   Positive means early; negative means late.
-- * delivered_late_count counts delivered orders arriving after the estimate.
-- * delivered_on_or_before_estimate counts orders delivered by the estimate.
-- * Only delivered orders with both valid dates are included.
-- Requires: orders
-- Uses estimated delivery date minus actual delivery date.
-- Positive days = delivered before estimate; negative = delivered late.
-- ============================================================================
SELECT
    COUNT(*) AS delivered_orders_with_both_dates,
    ROUND(AVG(DATEDIFF(
        STR_TO_DATE(order_estimated_delivery_date, '%Y-%m-%d %H:%i:%s'),
        STR_TO_DATE(order_delivered_customer_date, '%Y-%m-%d %H:%i:%s')
    )), 2) AS average_days_early_vs_estimate,
    SUM(STR_TO_DATE(order_delivered_customer_date, '%Y-%m-%d %H:%i:%s') >
        STR_TO_DATE(order_estimated_delivery_date, '%Y-%m-%d %H:%i:%s')) AS delivered_late_count,
    SUM(STR_TO_DATE(order_delivered_customer_date, '%Y-%m-%d %H:%i:%s') <=
        STR_TO_DATE(order_estimated_delivery_date, '%Y-%m-%d %H:%i:%s')) AS delivered_on_or_before_estimate
FROM orders
WHERE order_status = 'delivered'
  AND STR_TO_DATE(order_delivered_customer_date, '%Y-%m-%d %H:%i:%s') IS NOT NULL
  AND STR_TO_DATE(order_estimated_delivery_date, '%Y-%m-%d %H:%i:%s') IS NOT NULL;

-- ============================================================================
-- SECTION 10: CUSTOMER AND SELLER LOCATION
-- HOW TO READ RESULTS:
-- * Customer state output ranks customer populations by state.
-- * Seller state output ranks seller counts by state.
-- * These describe geographic distribution, not delivery distance or demand
--   adjusted for population.
-- Requires: customers and/or sellers
-- ============================================================================
SELECT customer_state, COUNT(DISTINCT customer_unique_id) AS customers
FROM customers
GROUP BY customer_state
ORDER BY customers DESC;

SELECT seller_state, COUNT(DISTINCT seller_id) AS sellers
FROM sellers
GROUP BY seller_state
ORDER BY sellers DESC;

-- ============================================================================
-- SECTION 11: FINAL BUSINESS KPI SNAPSHOT
-- HOW TO READ RESULTS:
-- * total_orders counts distinct order IDs in orders.
-- * customer_records_unique_people counts distinct customer_unique_id values
--   in the customers table (not only customers who placed an order).
-- * total_item_revenue and total_freight come from order_items.
-- * total_payment_value comes from order_payments and is a separate measure.
-- * orders_with_payments counts distinct orders represented in payments.
-- * Use these KPIs as a compact project summary; explain the different grains
--   and definitions when presenting them in a dashboard.
-- Requires: customers, orders, order_items, order_payments
-- Each metric is aggregated independently to avoid join multiplication.
-- ============================================================================
SELECT
    (SELECT COUNT(DISTINCT order_id) FROM orders) AS total_orders,
    (SELECT COUNT(DISTINCT customer_unique_id) FROM customers) AS customer_records_unique_people,
    (SELECT ROUND(SUM(price), 2) FROM order_items) AS total_item_revenue,
    (SELECT ROUND(SUM(freight_value), 2) FROM order_items) AS total_freight,
    (SELECT ROUND(SUM(payment_value), 2) FROM order_payments) AS total_payment_value,
    (SELECT COUNT(DISTINCT order_id) FROM order_payments) AS orders_with_payments;

-- ============================================================================
-- END OF SCRIPT
-- Recommended next step: save result grids / export key query results for
-- Power BI, then document findings and business recommendations.
-- ============================================================================

SELECT seller_state, COUNT(DISTINCT seller_id) AS sellers
FROM sellers
GROUP BY seller_state
ORDER BY sellers DESC; 