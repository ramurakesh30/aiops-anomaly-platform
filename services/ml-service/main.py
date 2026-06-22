import threading
import time

from fastapi import FastAPI

from consumer import create_consumer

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

            for message in consumer:

                print(
                    "FEATURE EVENT:",
                    message.value,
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


@app.get(
    "/health"
)
def health():

    return {

        "status":
        "healthy"

    }