import json

from fastapi import FastAPI

from kafka_producer import (
    create_producer
)

producer = None

from models import MetricRequest

from event_schema import (
    MetricEvent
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
    title="Metrics API"
)

producer = create_producer()

@app.on_event(
    "startup"
)
def startup():

    global producer

    producer = (
        create_producer()
    )

@app.get(
    "/health"
)
def health():

    return {

        "status":
        "healthy"

    }


@app.post(
    "/metrics"
)
def ingest_metric(
    request: MetricRequest
):

    event = MetricEvent.create(
        host=request.host,
        cpu=request.cpu,
        memory=request.memory,
        disk=request.disk
    )

    producer.send(
        "metrics.raw",
        event.model_dump()
    )

    producer.flush()

    return {
        "message": "Metric queued",
        "event_id": event.event_id
    }