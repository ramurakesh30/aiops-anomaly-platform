import json
import time

from kafka import KafkaProducer

from logging_config import (
    configure_logging
)

import logging

logger = logging.getLogger( __name__)

configure_logging()



def create_producer():

    while True:

        try:

            producer = KafkaProducer(

                bootstrap_servers=
                "kafka:9092",

                value_serializer=
                lambda value:
                json.dumps(
                    value,
                    default=str
                ).encode(
                    "utf-8"
                )

            )

            logger.info(
                "Connected to Kafka"
            )

            return producer

        except Exception as error:

            logger.error(
                f"Kafka unavailable: {error}"
            )

            time.sleep(
                5
            )