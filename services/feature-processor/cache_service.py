import json

from redis_client import (
    get_redis
)


redis_client = (
    get_redis()
)


def save_features(
    feature_event: dict
):

    host = (
        feature_event["host"]
    )

    key = (
        f"features:{host}"
    )

    redis_client.set(

        key,

        json.dumps(
            feature_event
        )

    )