from prometheus_client import Counter

ALERT_COUNT = Counter(

    "alerts_generated_total",

    "Generated alerts"

)