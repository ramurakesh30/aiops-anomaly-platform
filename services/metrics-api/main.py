
from fastapi import FastAPI

from kafka_producer import create_producer

producer = None

from models import MetricRequest

from event_schema import MetricEvent

from kafka_health import check_kafka

from metrics import REQUEST_COUNT

from fastapi.responses import PlainTextResponse

from prometheus_client import generate_latest, Histogram


from logging_config import configure_logging

import logging

logger = logging.getLogger(__name__)

configure_logging()

from tracing import configure_tracing

tracer = configure_tracing("metrics-api")

REQUEST_LATENCY = Histogram("request_latency_seconds", "Request latency")


app = FastAPI(title="Metrics API")

producer = create_producer()


@app.on_event("startup")
def startup():

    global producer

    producer = create_producer()


@app.get("/health")
def health():

    kafka = check_kafka()

    return {"status": "healthy" if kafka == "up" else "unhealthy", "kafka": kafka}


@REQUEST_LATENCY.time()
@app.post("/metrics")
def ingest_metric(request: MetricRequest):
    with tracer.start_as_current_span("ingest_metric"):
        print("TRACE CREATED", flush=True)
        REQUEST_COUNT.inc()

        event = MetricEvent.create(
            host=request.host, cpu=request.cpu, memory=request.memory, disk=request.disk
        )
        logger.info("request_id=%s metric queued host=%s", event.request_id, event.host)

        producer.send("metrics.raw", event.model_dump())

        producer.flush()

        return {"message": "Metric queued", "event_id": event.event_id}


@app.get("/metrics/prometheus")
def metrics():

    return PlainTextResponse(generate_latest())
