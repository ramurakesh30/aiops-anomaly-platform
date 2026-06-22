import threading
import time

from fastapi import FastAPI

from consumer import create_consumer

from cache_service import (
    get_features
)

from kafka_producer import (
    create_producer
)

from predictor import (
    predict
)

from redis_health import check_redis

from kafka_health import check_kafka

from fastapi.responses import PlainTextResponse

from prometheus_client import (
    generate_latest
)

from metrics import (
    ANOMALY_COUNT
)

from logging_config import (
    configure_logging
)

import logging

logger = logging.getLogger(
    __name__
)

configure_logging()

app = FastAPI(
    title="ML Service"
)


def consume():

    while True:

        try:

            print(
                "Creating Kafka consumer...",
                flush=True
            )

            consumer = (
                create_consumer()
            )

            print(
                "Connected to Kafka",
                flush=True
            )

            producer = create_producer()

            for message in consumer:

                event = (
                    message.value
                )

                print("FEATURE EVENT:", event, flush=True)

                request_id = event["request_id"]


                result = predict(

                    cpu=
                    event["cpu"],

                    memory=
                    event["memory"],

                    disk=
                    event["disk"]

                )

                logger.info(
                    "request_id=%s anomaly=%s score=%s",
                    request_id,
                    result["anomaly"],
                    result["score"]
                )

                if result["anomaly"]:

                    ANOMALY_COUNT.inc()

                    alert = {
                        "request_id":
                        event["request_id"],

                        "event_id":
                        event["event_id"],

                        "host":
                        event["host"],

                        "cpu":
                        event["cpu"],

                        "memory":
                        event["memory"],

                        "disk":
                        event["disk"],

                        "score":
                        result["score"]

                    }

                    producer.send(

                        "alerts.anomaly",

                        alert

                    )

                    producer.flush()

                    print(

                        f"ALERT CREATED: {alert}",

                        flush=True

                    )

        except Exception as error:

            print(
                f"Kafka unavailable: {error}",
                flush=True
            )

            time.sleep(
                5
            )


@app.on_event(
    "startup"
)
def startup():

    print(
        "ML Service startup",
        flush=True
    )

    threading.Thread(

        target=consume,

        daemon=True

    ).start()


@app.get("/health")
def health():

    redis = check_redis()

    kafka = check_kafka()

    status = (

        "healthy"

        if redis == "up"

        and kafka == "up"

        else "unhealthy"

    )

    return {

        "status": status,

        "redis": redis,

        "kafka": kafka

    }

@app.get(
    "/model-info"
)
def model_info():

    return {

        "model":
        "IsolationForest"

    }

@app.get(
    "/metrics/prometheus"
)
def metrics():

    return PlainTextResponse(
        generate_latest()
    )