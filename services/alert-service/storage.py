import json
from pathlib import Path


ALERT_FILE = (
    Path(
        "alerts.json"
    )
)


def save_alert(
    alert: dict
):

    existing = []

    if ALERT_FILE.exists():

        existing = json.loads(

            ALERT_FILE.read_text()

        )

    existing.append(
        alert
    )

    ALERT_FILE.write_text(

        json.dumps(

            existing,

            indent=2

        )

    )