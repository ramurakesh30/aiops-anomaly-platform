from models import FeatureEvent


def build_features(
    metric: dict
) -> FeatureEvent:

    cpu = metric["cpu"]

    memory = metric["memory"]

    disk = metric["disk"]

    cpu_memory_ratio = round(
        cpu / max(memory, 1),
        2
    )

    resource_pressure = round(
        (
            cpu +
            memory +
            disk
        ) / 3,
        2
    )

    return FeatureEvent(

        request_id=
        metric["request_id"],

        event_id=
        metric["event_id"],

        timestamp=
        metric["timestamp"],

        host=
        metric["host"],

        cpu=cpu,

        memory=memory,

        disk=disk,

        cpu_memory_ratio=
        cpu_memory_ratio,

        resource_pressure=
        resource_pressure

    )