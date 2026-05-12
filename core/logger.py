import logging
import os


# Create logs directory if missing
os.makedirs("logs", exist_ok=True)


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("logs/runtime.log"),
        logging.StreamHandler()
    ]
)


# Shared logger instance
logger = logging.getLogger("ANEX")