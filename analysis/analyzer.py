import pandas as pd
import matplotlib.pyplot as plt  
import seaborn as sns
import mysql.connector
import os
from config import MYSQL_CONFIG
from logger_config import logger
from tabulate import tabulate

excel_path = 'output/excel/'
chart_path = 'output/charts/'
os.makedirs(excel_path, exist_ok=True)
os.makedirs(chart_path, exist_ok=True)

def run_query(query):
    try:
        logger.debug(f"Executing query:\n{query}")
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        df = pd.read_sql(query, conn)
        conn.close()
        logger.info("Query executed successfully")
        return df
    except Exception as e:
        logger.exception("Error running query")
        raise

def save_outputs(df, filename, title=None, x=None, y=None, kind='bar'):
    try:
        logger.info(f"Saving data to Excel: {filename}.xlsx")
        df.to_excel(f'{excel_path}{filename}.xlsx', index=False)

        if x and y:
            plt.figure(figsize=(8, 4))
            if kind == 'line':
                sns.lineplot(data=df, x=x, y=y, marker='o')
            elif kind == 'bar':
                sns.barplot(data=df, x=x, y=y)
            elif kind == 'pie':
                plt.pie(df[y], labels=df[x], autopct='%1.1f%%')
            else:
                df.plot(kind=kind)

            plt.title(title or filename.replace("_", " ").title())
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig(f"{chart_path}{filename}.png")
            logger.info(f"Chart saved: {filename}.png")
            plt.show()

        # ✅ Print output to console in readable format
        if not df.empty:
            print(f"\n📋 {title or filename.replace('_', ' ').title()}")
            print(tabulate(df, headers='keys', tablefmt='pretty', showindex=False))
        else:
            print("⚠️ No data available to display.")

    except Exception as e:
        logger.exception(f"Failed to save outputs for: {filename}")



# --- 10 Analysis Functions ---

def top_closing_prices():
    df = run_query("SELECT date, close FROM googl_stock ORDER BY close DESC LIMIT 5")
    save_outputs(df, "top_closing_prices", "Top 5 Closing Prices", "date", "close")

def lowest_closing_prices():
    df = run_query("SELECT date, close FROM googl_stock ORDER BY close ASC LIMIT 5")
    save_outputs(df, "lowest_closing_prices", "Lowest Closing Prices", "date", "close")

def avg_volume_by_year():
    df = run_query("SELECT YEAR(date) as year, AVG(volume) as avg_vol FROM googl_stock GROUP BY year")
    save_outputs(df, "avg_volume_by_year", "Year-wise Average Volume", "year", "avg_vol", "line")

def monthly_avg_close():
    df = run_query("""
        SELECT YEAR(date) as yr, MONTH(date) as mo, AVG(close) as avg_close
        FROM googl_stock GROUP BY yr, mo
    """)
    df['period'] = df['yr'].astype(str) + '-' + df['mo'].astype(str)
    save_outputs(df, "monthly_avg_close", "Monthly Avg Close", "period", "avg_close", "line")

def bullish_vs_bearish():
    df = run_query("""
        SELECT 'Bullish' AS type, COUNT(*) AS days FROM googl_stock WHERE close > open
        UNION ALL
        SELECT 'Bearish', COUNT(*) FROM googl_stock WHERE close < open
    """)
    save_outputs(df, "bullish_bearish_days", "Bullish vs Bearish Days", "type", "days", "pie")

def highest_volume_days():
    df = run_query("SELECT date, volume FROM googl_stock ORDER BY volume DESC LIMIT 5")
    save_outputs(df, "highest_volume_days", "Top 5 Volume Days", "date", "volume")

def daily_price_range():
    df = run_query("SELECT date, high - low AS `range` FROM googl_stock")
    save_outputs(df, "daily_price_range", "Daily Price Range", "date", "range", "line")

def average_daily_gain():
    df = run_query("SELECT date, close - open AS gain FROM googl_stock")
    save_outputs(df, "daily_gains", "Daily Gains", "date", "gain", "line")

def yearwise_max_close():
    df = run_query("SELECT YEAR(date) as year, MAX(close) as max_close FROM googl_stock GROUP BY year")
    save_outputs(df, "yearwise_max_close", "Year-wise Max Close", "year", "max_close")

def total_trading_days():
    df = run_query("SELECT COUNT(*) AS total_days FROM googl_stock")
    print(df)
    logger.info(f"Total trading days: {df.iloc[0, 0]}")
