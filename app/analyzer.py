from app.logger_config import get_logger

def analyze_numeric_columns(df, logger=None):
    if logger is None:
        logger = get_logger("heart_app.analyzer")
        
    logger.info("Starting analysis on numeric columns...")

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        logger.error("No numeric columns found in dataset.")
        return None

    results = {}

    try:
        for col in numeric_df.columns:
            try:
                col_mean = numeric_df[col].mean()
                col_max = numeric_df[col].max()

                results[col] = {
                    "mean": float(col_mean),
                    "max": float(col_max)
                }

                logger.debug(f"Analyzed column '{col}' -> mean={col_mean:.3f}, max={col_max:.3f}")

            except Exception as e:
                logger.error(f"Error analyzing column '{col}': {e}", exc_info=True)

        logger.info(f"Analysis completed successfully across {len(results)} columns.")
        return results

    except Exception as e:
        logger.error(f"Unexpected error during analysis: {e}", exc_info=True)
        return None
