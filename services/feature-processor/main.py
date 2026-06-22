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

from cache_service import (
    save_features
)

from logging_config import (
    configure_logging
)

from kafka_health import check_kafka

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
                    "request_id=%s feature generated",
                    feature_event.request_id
                )

                save_features(
                    feature_event
                    .model_dump()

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

                
                print(
                    "SENT TO metrics.features",
                    flush=True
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


@app.get("/health")
def health():

    kafka = check_kafka()

    return {

        "status":

        "healthy"

        if kafka == "up"

        else "unhealthy",

        "kafka":

        kafka

    }
