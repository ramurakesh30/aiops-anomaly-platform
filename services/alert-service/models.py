from sqlalchemy import (
    Column,
    Float,
    Integer,
    String
)

from sqlalchemy.orm import (
    declarative_base
)

Base = declarative_base()


class Alert(Base):

    __tablename__ = "alerts"

    id = Column(
        Integer,
        primary_key=True
    )

    request_id = Column(
        String
    )
    
    event_id = Column(
        String
    )

    host = Column(
        String
    )

    cpu = Column(
        Float
    )

    memory = Column(
        Float
    )

    disk = Column(
        Float
    )

    score = Column(
        Float
    )
    severity = Column(
        String,
        nullable=True
    )