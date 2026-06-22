import json

from kafka import KafkaConsumer


def create_consumer():

    return KafkaConsumer(

        "metrics.features",

        bootstrap_servers=
        "kafka:9092",
        
        group_id="ml-service-v2",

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