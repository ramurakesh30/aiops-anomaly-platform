import json
import time

from kafka import KafkaProducer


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

            return producer

        except Exception:

            time.sleep(5)