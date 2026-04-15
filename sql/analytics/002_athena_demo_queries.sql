-- Athena demo queries for the real AWS MVP deployment.

-- 1. Validate that curated fact_orders is queryable.
select count(*) as total_orders
from fact_orders;

-- 2. Payment method mix for Myanmar commerce behavior.
select
    payment_method,
    count(*) as total_payments
from fact_payments
group by payment_method
order by total_payments desc;

-- 3. Distribution of stores by city.
select
    city_name,
    count(*) as total_stores
from dim_store
group by city_name
order by total_stores desc;

-- 4. Inventory health breakdown.
select
    stock_status,
    count(*) as product_count
from fact_inventory
group by stock_status
order by product_count desc;

-- 5. Daily revenue trend from curated orders.
select
    order_date,
    count(*) as total_orders,
    sum(net_amount_mmk) as total_revenue_mmk
from fact_orders
group by order_date
order by order_date;
