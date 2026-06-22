from prometheus_client import Counter

REQUEST_COUNT = Counter(

    "metrics_api_requests_total",

    "Total requests"

)