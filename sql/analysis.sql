-- totals
SELECT SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders, SUM(sales)/COUNT(DISTINCT order_id) avg_order FROM retail;

-- categories
SELECT category, SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders
FROM retail GROUP BY category ORDER BY profit DESC;

-- channels
SELECT channel, SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders
FROM retail GROUP BY channel ORDER BY profit DESC;

-- territories
SELECT territory, SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders
FROM retail GROUP BY territory ORDER BY profit DESC;

-- subcategories
SELECT subcategory, SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders
FROM retail GROUP BY subcategory ORDER BY profit DESC;

-- cost_check
SELECT estimated, SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders
FROM retail GROUP BY estimated ORDER BY profit DESC;

-- mix
SELECT channel, category, SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders
FROM retail GROUP BY channel, category ORDER BY profit DESC;

-- monthly
WITH m AS (SELECT substr(date,1,7) month, SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders
 FROM retail GROUP BY 1)
SELECT *, LAG(sales,12) OVER(ORDER BY month) prior_year_sales FROM m ORDER BY month;

-- years
-- Only complete calendar years.
SELECT substr(date,1,4) year, SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders
FROM retail WHERE date BETWEEN '2023-01-01' AND '2024-12-31' GROUP BY 1;

-- ranked
WITH products_sold AS (SELECT category, product, SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders
 FROM retail GROUP BY category, product)
SELECT *, DENSE_RANK() OVER(PARTITION BY category ORDER BY profit DESC) profit_rank
FROM products_sold ORDER BY category, profit_rank;

-- losses
SELECT product, SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders FROM retail
GROUP BY product HAVING SUM(profit)<0 ORDER BY profit;

-- discounts
SELECT CASE WHEN discount>0 THEN 'Discounted' ELSE 'Full price' END price_group,
 SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders, COUNT(*) line_count FROM retail GROUP BY 1;

-- below_average
SELECT territory, SUM(sales) sales, SUM(profit) profit, 100.0*SUM(profit)/SUM(sales) margin_pct, SUM(units) units, COUNT(DISTINCT order_id) orders FROM retail
GROUP BY territory HAVING SUM(profit)/SUM(sales) < (SELECT SUM(profit)/SUM(sales) FROM retail)
ORDER BY margin_pct;
