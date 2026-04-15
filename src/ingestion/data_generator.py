from __future__ import annotations

import random
from dataclasses import dataclass
from datetime import date, datetime, timedelta

import pandas as pd
from faker import Faker


fake = Faker()
random.seed(42)
Faker.seed(42)

MYANMAR_CITIES = [
    ("RGN", "Yangon", "Yangon Region"),
    ("MDY", "Mandalay", "Mandalay Region"),
    ("NPT", "Naypyidaw", "Union Territory"),
    ("TGI", "Taunggyi", "Shan State"),
    ("BGO", "Bago", "Bago Region"),
]

PAYMENT_METHODS = ["KBZPay", "Wave Pay", "AYA Pay", "Cash on Delivery"]
PRODUCT_CATEGORIES = ["Electronics", "Fashion", "Home", "Beauty", "Grocery"]
ORDER_STATUSES = ["placed", "confirmed", "shipped", "delivered"]


@dataclass(frozen=True)
class GenerationConfig:
    customer_count: int = 250
    product_count: int = 120
    store_count: int = 12
    order_count: int = 800
    inventory_records_per_store: int = 40
    start_date: str = "2026-01-01"
    days: int = 45


def generate_customers(count: int) -> pd.DataFrame:
    rows = []
    for index in range(1, count + 1):
        city_code, city_name, _ = random.choice(MYANMAR_CITIES)
        rows.append(
            {
                "customer_id": f"CUST{index:05d}",
                "customer_name": fake.name(),
                "phone_number": f"09{random.randint(100000000, 999999999)}",
                "city_code": city_code,
                "city_name": city_name,
                "signup_date": fake.date_between(start_date="-3y", end_date="today").isoformat(),
                "loyalty_tier": random.choice(["bronze", "silver", "gold"]),
            }
        )
    return pd.DataFrame(rows)


def generate_products(count: int) -> pd.DataFrame:
    rows = []
    for index in range(1, count + 1):
        category = random.choice(PRODUCT_CATEGORIES)
        rows.append(
            {
                "product_id": f"PROD{index:05d}",
                "product_name": f"{fake.word().title()} {category}",
                "category_name": category,
                "brand_name": random.choice(["Shwe", "Ayeyar", "Golden Lotus", "Thanlwin", "Mingalar"]),
                "seller_id": f"SELL{random.randint(1, 30):04d}",
                "unit_price_mmk": random.randint(2500, 250000),
            }
        )
    return pd.DataFrame(rows)


def generate_regions() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "region_id": city_code,
                "city_name": city_name,
                "state_region": state_region,
            }
            for city_code, city_name, state_region in MYANMAR_CITIES
        ]
    )


def generate_stores(count: int) -> pd.DataFrame:
    rows = []
    for index in range(1, count + 1):
        city_code, city_name, _ = random.choice(MYANMAR_CITIES)
        rows.append(
            {
                "store_id": f"STORE{index:04d}",
                "store_name": f"{city_name} Retail Hub {index}",
                "region_id": city_code,
                "city_name": city_name,
                "opened_date": fake.date_between(start_date="-5y", end_date="-30d").isoformat(),
            }
        )
    return pd.DataFrame(rows)


def generate_orders(customers: pd.DataFrame, stores: pd.DataFrame, order_count: int, start_date: str, days: int) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    rows_orders = []
    rows_items = []
    rows_payments = []
    base_date = datetime.fromisoformat(start_date)

    for index in range(1, order_count + 1):
        order_id = f"ORD{index:06d}"
        customer = customers.sample(1, random_state=index).iloc[0]
        store = stores.sample(1, random_state=index + 999).iloc[0]
        order_dt = base_date + timedelta(days=random.randint(0, days - 1), hours=random.randint(0, 23), minutes=random.randint(0, 59))
        item_count = random.randint(1, 4)
        gross_amount = 0

        for item_no in range(1, item_count + 1):
            product_id = f"PROD{random.randint(1, 120):05d}"
            quantity = random.randint(1, 3)
            unit_price = random.randint(2500, 250000)
            line_amount = quantity * unit_price
            gross_amount += line_amount
            rows_items.append(
                {
                    "order_item_id": f"{order_id}-ITEM{item_no}",
                    "order_id": order_id,
                    "product_id": product_id,
                    "quantity": quantity,
                    "unit_price_mmk": unit_price,
                    "line_amount_mmk": line_amount,
                }
            )

        discount = int(gross_amount * random.choice([0, 0.02, 0.05]))
        net_amount = gross_amount - discount
        payment_method = random.choice(PAYMENT_METHODS)

        rows_orders.append(
            {
                "order_id": order_id,
                "customer_id": customer["customer_id"],
                "store_id": store["store_id"],
                "order_timestamp": order_dt.isoformat(),
                "order_status": random.choice(ORDER_STATUSES),
                "payment_method": payment_method,
                "item_count": item_count,
                "gross_amount_mmk": gross_amount,
                "discount_amount_mmk": discount,
                "order_total_mmk": net_amount,
            }
        )

        rows_payments.append(
            {
                "payment_id": f"PAY{index:06d}",
                "order_id": order_id,
                "customer_id": customer["customer_id"],
                "payment_timestamp": (order_dt + timedelta(minutes=random.randint(1, 120))).isoformat(),
                "payment_method": payment_method,
                "payment_status": "paid",
                "payment_amount_mmk": net_amount,
            }
        )

    return pd.DataFrame(rows_orders), pd.DataFrame(rows_items), pd.DataFrame(rows_payments)


def generate_inventory(stores: pd.DataFrame, product_count: int, records_per_store: int) -> pd.DataFrame:
    rows = []
    snapshot_date = date.today().isoformat()
    for _, store in stores.iterrows():
        for _ in range(records_per_store):
            quantity = random.randint(0, 300)
            reorder_level = random.randint(20, 60)
            rows.append(
                {
                    "inventory_id": fake.uuid4()[:12].upper(),
                    "store_id": store["store_id"],
                    "product_id": f"PROD{random.randint(1, product_count):05d}",
                    "snapshot_date": snapshot_date,
                    "quantity_on_hand": quantity,
                    "reorder_level": reorder_level,
                    "stock_status": "low" if quantity <= reorder_level else "healthy",
                }
            )
    return pd.DataFrame(rows)


def generate_order_events(orders: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, row in orders.iterrows():
        order_dt = datetime.fromisoformat(row["order_timestamp"])
        for offset, status in enumerate(["placed", "confirmed", row["order_status"]]):
            rows.append(
                {
                    "event_id": fake.uuid4(),
                    "order_id": row["order_id"],
                    "event_timestamp": (order_dt + timedelta(minutes=offset * 30)).isoformat(),
                    "event_type": "order_status_changed",
                    "event_value": status,
                }
            )
    return pd.DataFrame(rows)


def generate_all_datasets(config: GenerationConfig | None = None) -> dict[str, pd.DataFrame]:
    cfg = config or GenerationConfig()
    customers = generate_customers(cfg.customer_count)
    products = generate_products(cfg.product_count)
    regions = generate_regions()
    stores = generate_stores(cfg.store_count)
    orders, order_items, payments = generate_orders(customers, stores, cfg.order_count, cfg.start_date, cfg.days)
    inventory = generate_inventory(stores, cfg.product_count, cfg.inventory_records_per_store)
    order_events = generate_order_events(orders)

    return {
        "customers": customers,
        "products": products,
        "regions": regions,
        "stores": stores,
        "orders": orders,
        "order_items": order_items,
        "payments": payments,
        "inventory": inventory,
        "order_events": order_events,
    }
