
import random
import uuid
from datetime import datetime, timedelta
from database import init_db, insert_orders

CUSTOMER_NAMES = [
    "Aarav Sharma", "Priya Patel", "Vikram Malhotra", "Ananya Iyer",
    "Rohan Verma", "Sneha Kulkarni", "Karthik Nair", "Pooja Reddy",
    "David Miller", "Elena Rostova", "Marcus Vance", "Sarah Jenkins"
]

WAREHOUSE_HUBS = [
    ("WH_CENTRAL", "Midwest Central Hub", "Midwest"),
    ("WH_EAST", "New Jersey Port Terminal", "Northeast"),
    ("WH_WEST", "Pacific Coast Logistics Hub", "West Coast"),
    ("WH_SOUTH", "Gulf Logistics Hub", "Southeast"),
]

CATEGORIES = [
    "Consumer Electronics",
    "Industrial Hardware",
    "Home Essentials",
    "Automotive Parts"
]


def generate_orders(num_orders=150):
    """Generate simulated warehouse fulfillment orders."""

    orders = []
    base_time = datetime.now() - timedelta(days=14)

    for i in range(num_orders):
        order_id = f"ORD_{str(uuid.uuid4())[:8]}"
        cust_name = random.choice(CUSTOMER_NAMES)
        _, wh_name, region = random.choice(WAREHOUSE_HUBS)
        category = random.choice(CATEGORIES)
        units = random.randint(1, 15)

        order_dt = base_time + timedelta(
            hours=i * 2 + random.randint(1, 4)
        )

        status = random.choices(
            ["Dispatched", "Delayed", "Backordered"],
            weights=[80, 12, 8]
        )[0]

        if status == "Dispatched":
            dispatch_hours = random.randint(4, 28)
        elif status == "Delayed":
            dispatch_hours = random.randint(36, 72)
        else:
            dispatch_hours = None

        if dispatch_hours is not None:
            dispatch_dt = order_dt + timedelta(hours=dispatch_hours)
            dispatch_str = dispatch_dt.strftime("%Y-%m-%d %H:%M:%S")
            lead_time = float(dispatch_hours)
        else:
            dispatch_str = None
            lead_time = None

        orders.append((
            order_id,
            cust_name,
            wh_name,
            region,
            category,
            units,
            order_dt.strftime("%Y-%m-%d %H:%M:%S"),
            dispatch_str,
            status,
            lead_time
        ))

    return orders


if __name__ == "__main__":
    init_db()

    order_data = generate_orders(150)
    inserted, skipped = insert_orders(order_data)

    print("\n========== SUPPLY CHAIN DATA INGESTION ==========")
    print(f"Total orders generated : {len(order_data)}")
    print(f"New orders inserted    : {inserted}")
    print(f"Duplicate orders skipped: {skipped}")
    print("=================================================")
