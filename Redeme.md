# Enterprise E-commerce ETL Pipeline

This project implements an ETL pipeline for processing e-commerce transaction data using Apache Airflow.

## Technologies Used
- Python
- Pandas
- Apache Airflow
- Docker
- PostgreSQL
- SQLAlchemy

## Pipeline Workflow
1. Extract data from CSV
2. Transform data (clean duplicates, handle nulls)
3. Load data into PostgreSQL

## Dataset Sample

| InvoiceNo | StockCode | Description | Quantity | InvoiceDate | UnitPrice | CustomerID |
|----------|-----------|-------------|----------|-------------|-----------|-----------|
| 536365 | 85123A | WHITE HANGING HEART T-LIGHT HOLDER | 6 | 12/1/2010 | 2.55 | 17850 |

## How to Run

Start Docker containers

docker-compose up

Open Airflow UI

http://localhost:8081

Trigger DAG

ecommerce_etl_dag

## Output
Cleaned data stored in PostgreSQL table:

ecommerce_sales