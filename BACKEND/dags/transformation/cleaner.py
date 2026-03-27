import pandas as pd

def clean_data():

    df = pd.read_csv(
        "/opt/airflow/dags/data/data.csv",
        encoding="latin1"
    )

    df = df.drop_duplicates()
    df = df.dropna()

    df.to_csv(
        "/opt/airflow/dags/data/cleaned_data.csv",
        index=False
    )

    print("Data transformed successfully")