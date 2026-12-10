@'
# E-Commerce Supply Chain Dispatch Analytics Pipeline

A Python-based data engineering project that simulates e-commerce order fulfillment across multiple warehouse hubs, stores order records in SQLite, and generates operational analytics using SQL and Pandas.

## Project Overview

This project demonstrates a basic data pipeline for monitoring warehouse fulfillment operations. It generates synthetic order data, inserts records into a SQLite database, and analyzes warehouse performance, product demand, dispatch statuses, and data quality.

## Tech Stack

- Python
- SQLite
- SQL
- Pandas
- UUID
- Datetime

## Key Features

- **Data Generation:** Simulates 150 e-commerce orders per execution.
- **Multi-Warehouse Operations:** Covers four warehouse hubs across different regions.
- **Order Status Tracking:** Tracks Dispatched, Delayed, and Backordered orders.
- **Database Ingestion:** Stores order records in a SQLite database.
- **Duplicate Handling:** Uses SQLite `INSERT OR IGNORE` to skip duplicate order IDs.
- **Operational Analytics:** Generates warehouse, category, dispatch status, and overall performance reports.
- **Data Quality Checks:** Identifies missing order IDs, invalid order quantities, invalid statuses, and inconsistent dispatch details.

## Pipeline Workflow

1. Generate synthetic e-commerce order records.
2. Initialize the SQLite database and fulfillment table.
3. Insert generated orders into the database.
4. Execute SQL queries using Pandas.
5. Generate operational analytics and data quality reports.

## Warehouse Hubs

- Midwest Central Hub — Midwest
- New Jersey Port Terminal — Northeast
- Pacific Coast Logistics Hub — West Coast
- Gulf Logistics Hub — Southeast

## Product Categories

- Consumer Electronics
- Industrial Hardware
- Home Essentials
- Automotive Parts

## Dispatch Statuses

- Dispatched
- Delayed
- Backordered

Dispatched orders have simulated lead times of 4–28 hours, while delayed orders have lead times of 36–72 hours. Backordered orders do not have dispatch timestamps or lead times.

## Project Structure

```text
supply-chain-dispatch-engine/
├── main.py
├── database.py
├── analytics.py
├── requirements.txt
├── .gitignore
└── README.md