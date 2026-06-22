from database import (
    SessionLocal
)

from models import (
    Alert
)


def save_alert(
    alert_data: dict
):

    db = SessionLocal()

    try:

        alert = Alert(
            
            request_id=
            alert_data["request_id"],
            
            event_id=
            alert_data["event_id"],

            host=
            alert_data["host"],

            cpu=
            alert_data["cpu"],

            memory=
            alert_data["memory"],

            disk=
            alert_data["disk"],

            score=
            alert_data["score"]

        )

        db.add(
            alert
        )

        db.commit()

    finally:

        db.close()