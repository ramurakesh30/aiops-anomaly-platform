import json
import time

from kafka import KafkaConsumer


def create_consumer():

    while True:

        try:

            consumer = KafkaConsumer(
                "metrics.raw.dlq",
                bootstrap_servers="kafka:9092",
                auto_offset_reset="earliest",
                value_deserializer=lambda value: json.loads(value.decode("utf-8")),
            )

            print("Connected to Kafka", flush=True)

            return consumer

        except Exception as error:

            print(f"Kafka unavailable: {error}", flush=True)

            time.sleep(5)
