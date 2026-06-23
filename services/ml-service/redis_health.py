from redis_client import get_redis


def check_redis():

    try:

        redis_client = get_redis()

        redis_client.ping()

        return "up"

    except Exception:

        return "down"
