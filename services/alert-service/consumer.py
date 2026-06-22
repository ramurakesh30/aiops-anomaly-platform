import json

from kafka import KafkaConsumer


def create_consumer():

    return KafkaConsumer(

        "alerts.anomaly",

        bootstrap_servers=
        "kafka:9092",

        group_id="alert-service",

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