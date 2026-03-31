from prefect import task, get_run_logger
import pandas as pd
from config.settings import OUTPUT_PATH


@task(name="load-data")
def load(data):
    logger = get_run_logger()

    logger.info("Starting load process")

    try:
        df = pd.DataFrame(data)
        df.to_csv(OUTPUT_PATH, index=False)

        logger.info(f"Saved {len(data)} records to {OUTPUT_PATH}")

    except Exception as e:
        logger.error(f"Error in load: {str(e)}")
        raise
