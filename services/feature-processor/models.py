from pydantic import BaseModel


class FeatureEvent(
    BaseModel
):

    request_id: str

    event_id: str

    timestamp: str

    host: str

    cpu: float

    memory: float

    disk: float

    cpu_memory_ratio: float

    resource_pressure: float