import logging
import os
import json
from datetime import datetime

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "name": record.name,
            "level": record.levelname,
            "message": record.getMessage(),
        }
        if record.exc_info:
            log_record["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_record)

def get_logger(name: str, log_level: str = "DEBUG", log_format: str = "text"):
    # Ensure logs directory exists
    os.makedirs("logs", exist_ok=True)

    # Validate and set log level
    level = getattr(logging, log_level.upper(), logging.DEBUG)

    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Formatters
    text_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    json_formatter = JsonFormatter()

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(text_formatter)

    # File handler
    if log_format.lower() == "json":
        file_handler = logging.FileHandler("logs/app.json")
        file_handler.setFormatter(json_formatter)
    else:
        file_handler = logging.FileHandler("logs/app.log")
        file_handler.setFormatter(text_formatter)
        
    file_handler.setLevel(level)

    # Avoid duplicate handlers
    if not logger.handlers:
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger
