import pandas as pd
import logging

logging.basicConfig(
    filename='logs/etl.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def extract_data(file_path):

    try:
        df = pd.read_csv(file_path, encoding="ISO-8859-1")

        logging.info(f"Extraction successful - {df.shape[0]} rows loaded")
        print("Data extracted successfully")

        return df

    except Exception as e:
        logging.error(f"Extraction failed: {e}")
        print("Error extracting data:", e)
        raise