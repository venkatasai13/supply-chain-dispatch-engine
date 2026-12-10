
import sqlite3


def init_db(db_name="supply_chain.db"):
    """Create the fulfillment orders table if it does not exist."""
    conn = sqlite3.connect(db_name)

    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS fulfillment_orders (
                order_id TEXT PRIMARY KEY,
                customer_name TEXT,
                warehouse_hub TEXT,
                region TEXT,
                item_category TEXT,
                order_units INTEGER,
                order_timestamp TIMESTAMP,
                dispatch_timestamp TIMESTAMP,
                dispatch_status TEXT,
                lead_time_hours REAL
            );
        """)
        conn.commit()
    finally:
        conn.close()


def insert_orders(orders, db_name="supply_chain.db"):
    """Batch insert orders and return inserted and skipped counts."""

    order_data = list(orders)

    if not order_data:
        return 0, 0

    conn = sqlite3.connect(db_name)

    try:
        with conn:
            before = conn.total_changes

            conn.executemany("""
                INSERT OR IGNORE INTO fulfillment_orders
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, order_data)

            inserted = conn.total_changes - before
            skipped = len(order_data) - inserted

        return inserted, skipped

    finally:
        conn.close()
