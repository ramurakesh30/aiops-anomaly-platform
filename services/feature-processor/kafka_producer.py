import json

from kafka import KafkaProducer


def create_producer():

    return KafkaProducer(

        bootstrap_servers=
        "kafka:9092",

        value_serializer=
        lambda value:
        json.dumps(
            value
        ).encode(
            "utf-8"
        )

    )