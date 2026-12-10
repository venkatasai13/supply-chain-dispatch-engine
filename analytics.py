
import sqlite3
import pandas as pd


def run_supply_chain_analytics(db_name="supply_chain.db"):
    """Generate warehouse, category, dispatch and data quality analytics."""

    conn = sqlite3.connect(db_name)

    try:
        # 1. Warehouse operational performance
        hub_query = """
        SELECT
            warehouse_hub,
            region,
            COUNT(*) AS total_orders,
            SUM(CASE WHEN dispatch_status = 'Dispatched' THEN 1 ELSE 0 END)
                AS dispatched_orders,
            SUM(CASE WHEN dispatch_status = 'Delayed' THEN 1 ELSE 0 END)
                AS delayed_orders,
            SUM(CASE WHEN dispatch_status = 'Backordered' THEN 1 ELSE 0 END)
                AS backordered_orders,
            ROUND(AVG(lead_time_hours), 2) AS avg_dispatch_lead_hours
        FROM fulfillment_orders
        GROUP BY warehouse_hub, region
        ORDER BY total_orders DESC;
        """

        # 2. Product category demand
        category_query = """
        SELECT
            item_category,
            COUNT(*) AS total_orders,
            SUM(order_units) AS total_units_ordered,
            SUM(
                CASE
                    WHEN dispatch_status IN ('Dispatched', 'Delayed')
                    THEN order_units
                    ELSE 0
                END
            ) AS units_in_dispatched_orders,
            ROUND(AVG(lead_time_hours), 2) AS avg_dispatch_lead_hours
        FROM fulfillment_orders
        GROUP BY item_category
        ORDER BY total_units_ordered DESC;
        """

        # 3. Dispatch status distribution
        status_query = """
        SELECT
            dispatch_status,
            COUNT(*) AS order_count,
            ROUND(
                COUNT(*) * 100.0 /
                NULLIF((SELECT COUNT(*) FROM fulfillment_orders), 0),
                2
            ) AS status_percentage
        FROM fulfillment_orders
        GROUP BY dispatch_status
        ORDER BY order_count DESC;
        """

        # 4. Overall operational summary
        summary_query = """
        SELECT
            COUNT(*) AS total_orders,
            SUM(CASE WHEN dispatch_status = 'Dispatched' THEN 1 ELSE 0 END)
                AS dispatched_orders,
            SUM(CASE WHEN dispatch_status = 'Delayed' THEN 1 ELSE 0 END)
                AS delayed_orders,
            SUM(CASE WHEN dispatch_status = 'Backordered' THEN 1 ELSE 0 END)
                AS backordered_orders,
            ROUND(AVG(lead_time_hours), 2) AS overall_avg_lead_hours,
            ROUND(
                SUM(CASE WHEN dispatch_status = 'Dispatched' THEN 1 ELSE 0 END)
                * 100.0 / NULLIF(COUNT(*), 0), 2
            ) AS dispatch_rate,
            ROUND(
                SUM(CASE WHEN dispatch_status = 'Delayed' THEN 1 ELSE 0 END)
                * 100.0 / NULLIF(COUNT(*), 0), 2
            ) AS delayed_rate,
            ROUND(
                SUM(CASE WHEN dispatch_status = 'Backordered' THEN 1 ELSE 0 END)
                * 100.0 / NULLIF(COUNT(*), 0), 2
            ) AS backorder_rate
        FROM fulfillment_orders;
        """

        # 5. Data quality checks
        quality_query = """
        SELECT
            COUNT(*) AS total_records,
            SUM(CASE WHEN order_id IS NULL OR TRIM(order_id) = '' THEN 1 ELSE 0 END)
                AS missing_order_ids,
            SUM(CASE WHEN order_units IS NULL OR order_units <= 0 THEN 1 ELSE 0 END)
                AS invalid_order_units,
            SUM(CASE
                WHEN dispatch_status NOT IN ('Dispatched', 'Delayed', 'Backordered')
                     OR dispatch_status IS NULL
                THEN 1 ELSE 0 END
            ) AS invalid_statuses,
            SUM(CASE
                WHEN dispatch_status = 'Backordered'
                     AND (dispatch_timestamp IS NOT NULL OR lead_time_hours IS NOT NULL)
                THEN 1
                WHEN dispatch_status IN ('Dispatched', 'Delayed')
                     AND (dispatch_timestamp IS NULL OR lead_time_hours IS NULL
                          OR lead_time_hours <= 0)
                THEN 1
                ELSE 0
            END) AS invalid_dispatch_details
        FROM fulfillment_orders;
        """

        df_hub = pd.read_sql_query(hub_query, conn)
        df_cat = pd.read_sql_query(category_query, conn)
        df_status = pd.read_sql_query(status_query, conn)
        df_summary = pd.read_sql_query(summary_query, conn)
        df_quality = pd.read_sql_query(quality_query, conn)

    finally:
        conn.close()

    print("\n" + "=" * 75)
    print("             SUPPLY CHAIN OPERATIONAL ANALYTICS")
    print("=" * 75)

    print("\n1. OVERALL OPERATIONAL SUMMARY")
    print(df_summary.to_string(index=False))

    print("\n2. WAREHOUSE REGIONAL PERFORMANCE")
    print(df_hub.to_string(index=False))

    print("\n3. PRODUCT CATEGORY DEMAND")
    print(df_cat.to_string(index=False))

    print("\n4. DISPATCH STATUS DISTRIBUTION")
    print(df_status.to_string(index=False))

    print("\n5. DATA QUALITY REPORT")
    print(df_quality.to_string(index=False))

    print("\n" + "=" * 75)


if __name__ == "__main__":
    run_supply_chain_analytics()
