import time

from app.pipelines.embedding_pipeline import run_embedding_pipeline
from app.core.logger import logger


def run_embedding_worker():

    logger.info("Embedding worker started")

    while True:

        try:

            logger.info("Running embedding pipeline")

            run_embedding_pipeline()

        except Exception:
            logger.exception("Embedding worker failure")

        # Run every 6 hours
        time.sleep(21600)