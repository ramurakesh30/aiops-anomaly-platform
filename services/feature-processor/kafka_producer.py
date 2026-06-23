import time
import json

from kafka import KafkaProducer


def create_producer():

    while True:

        try:

            producer = KafkaProducer(
                bootstrap_servers="kafka:9092",
                value_serializer=lambda value: json.dumps(value, default=str).encode(
                    "utf-8"
                ),
            )

            print("Connected to Kafka Producer", flush=True)

            return producer

        except Exception as error:

            print(f"Kafka unavailable: {error}", flush=True)

            time.sleep(5)
