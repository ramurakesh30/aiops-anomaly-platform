from prometheus_client import Counter

DLQ_EVENTS = Counter("dlq_events_total", "Messages sent to DLQ")

FEATURE_EVENTS = Counter("feature_events_total", "Feature events processed")
