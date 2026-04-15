create schema if not exists retail_analytics;

create table if not exists retail_analytics.dim_region (
    region_key integer identity(1, 1),
    region_id varchar(32) not null,
    city_name varchar(100) not null,
    state_region varchar(100) not null,
    is_active boolean default true,
    created_at timestamp default getdate(),
    primary key (region_key)
);

create table if not exists retail_analytics.dim_store (
    store_key integer identity(1, 1),
    store_id varchar(32) not null,
    store_name varchar(255) not null,
    region_id varchar(32) not null,
    city_name varchar(100) not null,
    opened_date date,
    is_active boolean default true,
    created_at timestamp default getdate(),
    primary key (store_key)
);

create table if not exists retail_analytics.dim_customer (
    customer_key bigint identity(1, 1),
    customer_id varchar(32) not null,
    customer_name varchar(255),
    phone_number varchar(32),
    city_name varchar(100),
    signup_date date,
    loyalty_tier varchar(50),
    is_active boolean default true,
    created_at timestamp default getdate(),
    primary key (customer_key)
);

create table if not exists retail_analytics.dim_product (
    product_key bigint identity(1, 1),
    product_id varchar(32) not null,
    product_name varchar(255) not null,
    category_name varchar(100),
    brand_name varchar(100),
    seller_id varchar(32),
    unit_price_mmk decimal(18, 2),
    is_active boolean default true,
    created_at timestamp default getdate(),
    primary key (product_key)
);

create table if not exists retail_analytics.dim_date (
    date_key integer not null,
    full_date date not null,
    day_of_week integer,
    day_name varchar(20),
    month_number integer,
    month_name varchar(20),
    quarter_number integer,
    year_number integer,
    primary key (date_key)
);

create table if not exists retail_analytics.fact_orders (
    order_fact_key bigint identity(1, 1),
    order_id varchar(32) not null,
    customer_id varchar(32) not null,
    store_id varchar(32) not null,
    order_date_key integer not null,
    order_status varchar(50),
    payment_method varchar(50),
    item_count integer,
    gross_amount_mmk decimal(18, 2),
    discount_amount_mmk decimal(18, 2),
    net_amount_mmk decimal(18, 2),
    created_at timestamp default getdate(),
    primary key (order_fact_key)
)
distkey(order_date_key)
sortkey(order_date_key, store_id);

create table if not exists retail_analytics.fact_order_items (
    order_item_fact_key bigint identity(1, 1),
    order_id varchar(32) not null,
    order_item_id varchar(32) not null,
    product_id varchar(32) not null,
    customer_id varchar(32) not null,
    store_id varchar(32) not null,
    order_date_key integer not null,
    quantity integer,
    unit_price_mmk decimal(18, 2),
    line_amount_mmk decimal(18, 2),
    created_at timestamp default getdate(),
    primary key (order_item_fact_key)
)
distkey(product_id)
sortkey(order_date_key, product_id);

create table if not exists retail_analytics.fact_payments (
    payment_fact_key bigint identity(1, 1),
    payment_id varchar(32) not null,
    order_id varchar(32) not null,
    customer_id varchar(32) not null,
    payment_date_key integer not null,
    payment_method varchar(50),
    payment_status varchar(50),
    payment_amount_mmk decimal(18, 2),
    created_at timestamp default getdate(),
    primary key (payment_fact_key)
)
distkey(payment_date_key)
sortkey(payment_date_key, payment_method);

create table if not exists retail_analytics.fact_inventory (
    inventory_fact_key bigint identity(1, 1),
    inventory_id varchar(32) not null,
    product_id varchar(32) not null,
    store_id varchar(32) not null,
    snapshot_date_key integer not null,
    quantity_on_hand integer,
    reorder_level integer,
    stock_status varchar(50),
    created_at timestamp default getdate(),
    primary key (inventory_fact_key)
)
distkey(snapshot_date_key)
sortkey(snapshot_date_key, store_id, product_id);
