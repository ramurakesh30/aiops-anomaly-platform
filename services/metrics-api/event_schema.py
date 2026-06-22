from datetime import datetime
from uuid import uuid4

from pydantic import BaseModel


class MetricEvent(
    BaseModel
):
    request_id: str
    
    event_id: str

    timestamp: datetime

    host: str

    cpu: float

    memory: float

    disk: float

    @classmethod
    def create(
        cls,
        host: str,
        cpu: float,
        memory: float,
        disk: float
    ):

        return cls(
            
            request_id=str(
                uuid4()
            ),
            event_id=str(
                uuid4()
            ),

            timestamp=
            datetime.utcnow(),

            host=host,

            cpu=cpu,

            memory=memory,

            disk=disk

        )