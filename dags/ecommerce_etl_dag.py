from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import pandas as pd
from sqlalchemy import create_engine


# Default arguments for DAG
default_args = {
    'owner': 'airflow',
    'retries': 2,
    'retry_delay': timedelta(minutes=2)
}


# Extract Function
def extract_data():

    df = pd.read_csv("/opt/airflow/dags/data/data.csv", encoding="ISO-8859-1")

    df.to_csv("/opt/airflow/dags/data/raw_data.csv", index=False)

    print("Data extracted successfully")


# Transform Function
def transform_data():

    df = pd.read_csv(
        "/opt/airflow/dags/data/raw_data.csv",
        encoding="latin1"
    )

    df = df.drop_duplicates()
    df = df.dropna()

    df.to_csv(
        "/opt/airflow/dags/data/cleaned_data.csv",
        index=False
    )

    print("Data transformed successfully")


# Load Function
def load_data():

    df = pd.read_csv("/opt/airflow/dags/data/cleaned_data.csv")

    engine = create_engine(
        "postgresql://airflow:airflow@postgres:5432/airflow"
    )

    df.to_sql(
        "ecommerce_sales",
        engine,
        if_exists="replace",
        index=False
    )

    print("Data loaded into PostgreSQL successfully")


# DAG Definition
with DAG(
    dag_id='ecommerce_etl_dag',
    default_args=default_args,
    start_date=datetime(2024, 1, 1),
    schedule_interval='@daily',
    catchup=False
) as dag:


    extract_task = PythonOperator(
        task_id='extract_data',
        python_callable=extract_data
    )


    transform_task = PythonOperator(
        task_id='transform_data',
        python_callable=transform_data
    )


    load_task = PythonOperator(
        task_id='load_data',
        python_callable=load_data
    )


    extract_task >> transform_task >> load_task