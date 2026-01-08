import pandas as pd
import os
from sqlalchemy import create_engine
import logging

logging.basicConfig(
    filename="ingestion_db.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="w"
)
from sqlalchemy import create_engine, text
import psycopg2

def create_database_and_engine():
    username = 'postgres' # default username
    password = '1234' # replace with your password
    host = 'localhost' # or your host address
    port = '1234' # default port for PostgreSQL
    database = 'inventory' # replace with your database name

    # Now, create the engine for the 'inventory' database
    engine = create_engine(f'postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}')
    return engine

engine = create_database_and_engine()

def ingest_db(df,table_name,engine):
    df.to_sql(table_name, con=engine,if_exists= 'replace',index=False, chunksize=10000)

def load_raw_data():
    logging.info("Starting raw data load process.")
    for file in os.listdir('data'):
        if file.endswith('.csv'):
            try:
                df = pd.read_csv('data/'+file)
                logging.info(f"Processing {file} with shape {df.shape}")
                ingest_db(df, file[:-4], engine)
                logging.info(f"Successfully ingested {file}")
            except Exception as e:
                logging.exception(f"An error occurred while processing {file}:")
    logging.info("Raw data load process finished.")

load_raw_data()