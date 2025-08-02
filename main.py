from etl.etl_process import run_etl
from analysis import analyzer
from logger_config import logger

def display_menu():
    print("\n📊 Available Analysis Options:")
    options = {
        "1": "Top 5 Closing Prices",
        "2": "Lowest 5 Closing Prices",
        "3": "Average Volume by Year",
        "4": "Monthly Average Close",
        "5": "Bullish vs Bearish Days",
        "6": "Highest Volume Days",
        "7": "Daily Price Range",
        "8": "Daily Gain (Close - Open)",
        "9": "Year-wise Maximum Close",
        "10": "Total Trading Days",
        "0": "Exit"
    }
    for k, v in options.items():
        print(f" {k}. {v}")
    return options

def run_analysis(option):
    mapping = {
        "1": analyzer.top_closing_prices,
        "2": analyzer.lowest_closing_prices,
        "3": analyzer.avg_volume_by_year,
        "4": analyzer.monthly_avg_close,
        "5": analyzer.bullish_vs_bearish,
        "6": analyzer.highest_volume_days,
        "7": analyzer.daily_price_range,
        "8": analyzer.average_daily_gain,
        "9": analyzer.yearwise_max_close,
        "10": analyzer.total_trading_days
    }
    func = mapping.get(option)
    if func:
        try:
            logger.info(f"Running analysis: {option}")
            func()
        except Exception as e:
            logger.exception(f"Error running analysis option {option}")
            print("❌ Analysis failed. Check logs for more info.")

def main():
    try:
        print("📥 Running ETL process...")
        run_etl()
        logger.info("ETL successfully completed.")

        while True:
            options = display_menu()
            choice = input("\nEnter your choice: ").strip()
            if choice == "0":
                print("👋 Exiting.")
                logger.info("Exited by user.")
                break
            elif choice in options:
                run_analysis(choice)
            else:
                print("❗ Invalid option. Try again.")
    except Exception as e:
        logger.exception("Critical failure in main application")

if __name__ == "__main__":
    main()
