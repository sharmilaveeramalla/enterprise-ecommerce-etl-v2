from extraction.extractor import extract_data
from transformation.cleaner import clean_data
from load.loader import load_data

print("Starting ETL Process...")

df = extract_data("data/data.csv")
df_clean = clean_data(df)
load_data(df_clean)

print("ETL Completed Successfully!")