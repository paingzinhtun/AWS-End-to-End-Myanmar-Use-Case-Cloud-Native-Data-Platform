select
    d.year_number,
    d.month_number,
    s.city_name,
    sum(f.net_amount_mmk) as monthly_revenue_mmk,
    count(distinct f.order_id) as total_orders,
    avg(f.net_amount_mmk) as avg_order_value_mmk
from retail_analytics.fact_orders f
join retail_analytics.dim_date d
  on f.order_date_key = d.date_key
join retail_analytics.dim_store s
  on f.store_id = s.store_id
group by 1, 2, 3
order by 1, 2, 3;

select
    payment_method,
    sum(payment_amount_mmk) as payment_volume_mmk
from retail_analytics.fact_payments
group by 1
order by 2 desc;
