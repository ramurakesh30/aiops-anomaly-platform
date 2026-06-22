from pydantic import BaseModel


class MetricRequest(
    BaseModel
):

    host: str

    cpu: float

    memory: float

    disk: float