import threading

from fastapi import FastAPI

from consumer import create_consumer

from feature_engineering import build_features

from kafka_producer import create_producer

from cache_service import save_features

from logging_config import configure_logging

from kafka_health import check_kafka

from fastapi.responses import PlainTextResponse

from prometheus_client import generate_latest

from metrics import DLQ_EVENTS, FEATURE_EVENTS

import logging

logger = logging.getLogger(__name__)

configure_logging()

from tracing import configure_tracing

tracer = configure_tracing("feature-processor")


app = FastAPI(title="Feature Processor")
logger.info("MAIN.PY LOADED")


def consume():

    logger.info("Consumer thread starting...")

    producer = create_producer()

    while True:

        try:

            logger.info("Creating Kafka consumer...")

            consumer = create_consumer()

            logger.info("Connected to Kafka")

            for message in consumer:

                with tracer.start_as_current_span("generate_features"):
                    print("TRACE CREATED", flush=True)

                    metric = message.value

                    feature_event = build_features(metric)
                    FEATURE_EVENTS.inc()

                    logger.info(
                        "request_id=%s feature generated", feature_event.request_id
                    )

                    save_features(feature_event.model_dump())

                    logger.info(f"Feature generated: " f"{feature_event.model_dump()}")

                    producer.send("metrics.features", feature_event.model_dump())

                    producer.flush()

                    print("SENT TO metrics.features", flush=True)

        except Exception as error:

            logger.error(f"DLQ EVENT: {error}")

            DLQ_EVENTS.inc()

            producer.send("metrics.raw.dlq", {"error": str(error), "payload": metric})

            producer.flush()

            logger.error(
                "request_id=%s sent to dlq error=%s", metric.get("request_id"), error
            )


@app.on_event("startup")
def startup():

    logger.info("STARTUP EVENT FIRED")

    threading.Thread(target=consume, daemon=True).start()


@app.get("/health")
def health():

    kafka = check_kafka()

    return {"status": "healthy" if kafka == "up" else "unhealthy", "kafka": kafka}


@app.get("/metrics/prometheus")
def metrics():

    return PlainTextResponse(generate_latest())
