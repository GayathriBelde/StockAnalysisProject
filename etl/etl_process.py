import pandas as pd
import numpy as np
import mysql.connector
from config import MYSQL_CONFIG
from logger_config import logger

def run_etl():
    try:
        logger.info("Reading CSV file")
        df = pd.read_csv('data/GOOGL.csv')
        df.dropna(inplace=True)
        df['Date'] = pd.to_datetime(df['Date'])
        df.columns = [col.lower().replace(" ", "_") for col in df.columns]
        df['volume'] = df['volume'].astype(int)

        logger.info("Connecting to MySQL database")
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        cursor = conn.cursor()

        logger.info("Dropping existing googl_stock table if it exists")
        cursor.execute("DROP TABLE IF EXISTS googl_stock")

        logger.info("Creating googl_stock table")
        cursor.execute("""
            CREATE TABLE googl_stock (
                date DATE, open FLOAT, high FLOAT, low FLOAT,
                close FLOAT, adj_close FLOAT, volume BIGINT
            )
        """)

        logger.info("Inserting data into googl_stock table")
        for _, row in df.iterrows():
            cursor.execute("""
                INSERT INTO googl_stock (date, open, high, low, close, adj_close, volume)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, tuple(row))

        conn.commit()
        logger.info("ETL process completed and committed successfully")

    except mysql.connector.Error as db_err:
        logger.exception("Database error during ETL process")
        raise db_err
    except Exception as e:
        logger.exception("General error during ETL process")
        raise e
    finally:
        if 'conn' in locals() and conn.is_connected():
            conn.close()
            logger.info("Database connection closed")

# Optional: Run as script
if __name__ == "__main__":
    run_etl()
