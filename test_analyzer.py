import pytest
import pandas as pd
from etl.etl_process import run_etl
from analysis.analyzer import run_query

def test_run_query_success():
    # This should run without error if table exists
    df = run_query("SELECT * FROM googl_stock LIMIT 1")
    assert df is not None
    assert not df.empty

def test_run_query_failure():
    with pytest.raises(Exception):
        run_query("SELECT * FROM non_existing_table")
def test_etl_process_runs_without_error():
    try:
        run_etl()
    except Exception as e:
        pytest.fail(f"ETL process failed with exception: {e}")

def test_top_closing_prices_query():
    df = run_query("SELECT date, close FROM googl_stock ORDER BY close DESC LIMIT 5")
    assert not df.empty, "Top closing prices result is empty"
    assert 'close' in df.columns, "Missing 'close' column"

def test_volume_by_year_query():
    df = run_query("SELECT YEAR(date) as year, AVG(volume) as avg_vol FROM googl_stock GROUP BY year")
    assert not df.empty, "Average volume by year result is empty"
    assert 'avg_vol' in df.columns, "Missing 'avg_vol' column"

def test_monthly_avg_close_query():
    df = run_query("""
        SELECT YEAR(date) as yr, MONTH(date) as mo, AVG(close) as avg_close
        FROM googl_stock GROUP BY yr, mo
    """)
    assert not df.empty, "Monthly average close query returned no data"
    assert 'avg_close' in df.columns, "Missing 'avg_close' column"

def test_gain_column_calculation():
    df = run_query("SELECT date, close - open AS gain FROM googl_stock")
    assert not df.empty, "Daily gains query returned no data"
    assert 'gain' in df.columns, "Missing 'gain' column"
