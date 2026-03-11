import pandas as pd
from app.logger_config import get_logger

def load_csv(path: str, logger=None):
    if logger is None:
        logger = get_logger("heart_app.data_loader")
        
    logger.info(f"Attempting to load dataset from: {path}")

    try:
        df = pd.read_csv(path)
        logger.debug(f"Dataset loaded successfully with shape: {df.shape}")
        logger.debug(f"Columns found: {list(df.columns)}")
        return df

    except FileNotFoundError:
        logger.error(f"File not found at path: {path}. Please check the path.", exc_info=True)

    except pd.errors.EmptyDataError:
        logger.error(f"The file at {path} is empty.", exc_info=True)

    except Exception as e:
        logger.error(f"Unexpected error occurred while loading {path}: {e}", exc_info=True)
        
    return None
