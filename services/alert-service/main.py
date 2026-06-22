import threading
import time
from pathlib import Path
import json

from fastapi import FastAPI

from consumer import (
    create_consumer
)

from repository import (
    save_alert
)

from database import (
    SessionLocal
)

from models import (
    Alert
)

from fastapi.responses import PlainTextResponse

from prometheus_client import (
    generate_latest
)

from postgres_health import (
    check_postgres
)

from kafka_health import (
    check_kafka
)

from metrics import ALERT_COUNT

from logging_config import (
    configure_logging
)

import logging

logger = logging.getLogger(
    __name__
)

configure_logging()

app = FastAPI(
    title="Alert Service"
)


def consume():

    while True:

        try:

            consumer = (
                create_consumer()
            )

            print(
                "Connected to Kafka",
                flush=True
            )

            for message in consumer:

                alert = (
                    message.value
                )

                request_id = alert["request_id"]

                print(

                    f"ALERT RECEIVED: {alert}",

                    flush=True

                )

                ALERT_COUNT.inc()

                save_alert(
                    alert
                )
                
                logger.info(
                    "request_id=%s alert persisted",
                    request_id
                )

        except Exception as error:

            print(
                error,
                flush=True
            )

            time.sleep(5)


@app.on_event(
    "startup"
)
def startup():

    threading.Thread(

        target=consume,

        daemon=True

    ).start()


@app.get("/health")
def health():

    postgres = check_postgres()

    kafka = check_kafka()

    status = (

        "healthy"

        if postgres == "up"

        and kafka == "up"

        else "unhealthy"

    )

    return {

        "status": status,

        "postgres": postgres,

        "kafka": kafka

    }

@app.get("/alerts")
def get_alerts():

    db = SessionLocal()

    try:

        alerts = db.query(
            Alert
        ).all()

        return [

            {
                "request_id":
                a.request_id,

                "event_id":
                a.event_id,

                "host":
                a.host,

                "score":
                a.score

            }

            for a in alerts

        ]

    finally:

        db.close()

@app.get(
    "/metrics/prometheus"
)
def metrics():

    return PlainTextResponse(
        generate_latest()
    )