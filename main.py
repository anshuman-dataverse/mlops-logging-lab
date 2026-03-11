import argparse
import yaml
from pathlib import Path
from app.logger_config import get_logger
from app.data_loader import load_csv
from app.analyzer import analyze_numeric_columns

def parse_args():
    parser = argparse.ArgumentParser(description="MLOps Logging Lab - Heart Disease Dataset Analysis")
    parser.add_argument("--config", type=str, default="config.yaml", help="Path to configuration file")
    parser.add_argument("--data_path", type=str, help="Override path to the CSV dataset")
    parser.add_argument("--log_level", type=str, choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"], help="Override logging level")
    parser.add_argument("--log_format", type=str, choices=["text", "json"], help="Override log formatting")
    return parser.parse_args()

def load_config(config_path: str) -> dict:
    if Path(config_path).exists():
        with open(config_path, "r") as f:
            return yaml.safe_load(f) or {}
    return {}

def main():
    args = parse_args()
    config = load_config(args.config)
    
    # Override config with CLI args if provided
    data_path = args.data_path or config.get("data_path", "heart.csv")
    log_level = args.log_level or config.get("log_level", "DEBUG")
    log_format = args.log_format or config.get("log_format", "text")

    # Initialize Logger
    logger = get_logger("heart_app.main", log_level=log_level, log_format=log_format)
    logger.info("Application started.")

    # Load dataset
    df = load_csv(data_path, logger=logger)

    if df is None:
        logger.error("Dataset failed to load. Stopping application.")
        return

    # Run analysis
    results = analyze_numeric_columns(df, logger=logger)

    if results is None:
        logger.error("Analysis failed. No results to display.")
        return

    # Print results to terminal nicely
    logger.info("Final Results:\n")
    for col, stats in results.items():
        print(f"{col} -> mean: {stats['mean']:.3f}, max: {stats['max']:.3f}")

    logger.info("Application finished successfully.")

if __name__ == "__main__":
    main()
