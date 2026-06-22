import json

from kafka import KafkaConsumer


def create_consumer():

    return KafkaConsumer(

        "metrics.features",

        bootstrap_servers=
        "kafka:9092",

        auto_offset_reset=
        "earliest",

        value_deserializer=
        lambda value:
        json.loads(
            value.decode(
                "utf-8"
            )
        )

    )