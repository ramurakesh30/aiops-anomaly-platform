from kafka import KafkaConsumer


def check_kafka():

    try:

        consumer = KafkaConsumer(

            bootstrap_servers="kafka:9092",

            request_timeout_ms=3000

        )

        consumer.close()

        return "up"

    except Exception:

        return "down"