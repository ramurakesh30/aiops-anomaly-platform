import threading
import time

from fastapi import FastAPI

from consumer import create_consumer

from common.logging_config import (
    configure_logging
)

import logging

configure_logging()

logger = logging.getLogger(
    __name__
)

app = FastAPI(
    title="Feature Processor"
)
logger.info(
    "MAIN.PY LOADED"
)


def consume():

    logger.info("Consumer thread starting...")

    while True:

        try:

            logger.info("Creating Kafka consumer...")

            consumer = create_consumer()

            logger.info("Connected to Kafka")

            for message in consumer:

                logger.info(
                    "RECEIVED EVENT:",
                    message.value
                )

        except Exception as error:

            logger.error(
                f"Consumer error: {error}"
            )

@app.on_event(
    "startup"
)
def startup():

    logger.info(
        "STARTUP EVENT FIRED"
    )

    threading.Thread(

        target=consume,

        daemon=True

    ).start()


@app.get(
    "/health"
)
def health():

    logger.info(
        "HEALTH ENDPOINT CALLED"
    )

    return {

        "status":
        "healthy"

    }