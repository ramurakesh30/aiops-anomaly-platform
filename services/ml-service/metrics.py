from prometheus_client import Counter

ANOMALY_COUNT = Counter(

    "anomalies_detected_total",

    "Detected anomalies"

)