import json

from redis_client import (
    get_redis
)

redis_client = (
    get_redis()
)


def get_features(
    host: str
):

    value = redis_client.get(

        f"features:{host}"

    )

    if not value:

        return None

    return json.loads(
        value
    )