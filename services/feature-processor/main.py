import threading
import time

from fastapi import FastAPI

from consumer import create_consumer

from feature_engineering import (
    build_features
)

from kafka_producer import (
    create_producer
)

from logging_config import (
    configure_logging
)

import logging

logger = logging.getLogger(
    __name__
)

configure_logging()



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

            producer = create_producer()

            for message in consumer:

                metric = (
                    message.value
                )

                feature_event = (
                    build_features(
                        metric
                    )
                )

                logger.info(
                    f"Feature generated: "
                    f"{feature_event.model_dump()}"
                )

                producer.send(

                    "metrics.features",

                    feature_event
                    .model_dump()

                )

                producer.flush()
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