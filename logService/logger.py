import logging

logger = logging.getLogger("wellness_logger")
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler("wellness.log", encoding="utf-8")
formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s"
)
file_handler.setFormatter(formatter)

logger.addHandler(file_handler)