from sqlalchemy import text

from database import SessionLocal


def check_postgres():

    try:

        db = SessionLocal()

        db.execute(

            text("SELECT 1")

        )

        db.close()

        return "up"

    except Exception:

        return "down"