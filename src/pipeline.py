# Run the entire pipeline using the following code:-
# python src/pipeline.py 

import logging
import time

from extract import extract_data, ROOT
from transform import transform_data, save_outputs
from load import load_data
from analyze import run_analytics

(ROOT / "logs").mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(
            ROOT / "logs" / "pipeline.log"
        ),
        logging.StreamHandler()
    ]
)


def run_pipeline():

    start = time.perf_counter()

    try:
        logging.info("ETL pipeline started")

        logging.info("Extracting source data")
        raw = extract_data()

        logging.info("Transforming and validating data")
        clean, rejected, audit = transform_data(raw)

        save_outputs(clean, rejected, audit)

        logging.info("Loading validated data")
        load_data(clean)

        logging.info("Executing SQL analytics")
        run_analytics()

        elapsed = time.perf_counter() - start

        logging.info(
            f"Pipeline completed in {elapsed:.2f} seconds"
        )

    except Exception:
        logging.exception("Pipeline execution failed")
        raise


if __name__ == "__main__":
    run_pipeline()