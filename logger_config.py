import logging
from logging.handlers import TimedRotatingFileHandler
import os

# Ensure log directory exists
log_dir = "logs"
os.makedirs(log_dir, exist_ok=True)

# Configure the logger
logger = logging.getLogger("StockAnalysisLogger")
logger.setLevel(logging.DEBUG)  # Capture everything

# Rotating file handler (daily rotation, 7 backups)
file_handler = TimedRotatingFileHandler(
    filename=os.path.join(log_dir, "stock_analysis.log"),
    when="midnight",
    interval=1,
    backupCount=7,
    encoding='utf-8'
)

# Formatter
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)

# Avoid duplicate handlers on re-import
if not logger.hasHandlers():
    logger.addHandler(file_handler)

# Also log to console for dev purposes
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)
