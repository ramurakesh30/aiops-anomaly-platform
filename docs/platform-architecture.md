                   ┌─────────────┐
                   │ Metrics API │
                   └──────┬──────┘
                          │
                          ▼
                  Kafka Topic
                   metrics.raw
                          │
                          ▼
              ┌────────────────────┐
              │ Feature Processor  │
              └──────┬─────────────┘
                     │
                     ▼
                Redis Cache
                     │
                     ▼
                Kafka Topic
              metrics.features
                     │
                     ▼
               ┌───────────┐
               │ ML Service│
               └─────┬─────┘
                     │
                     ▼
              Kafka Topic
             alerts.anomaly
                     │
                     ▼
              ┌────────────┐
              │ Alert Svc  │
              └─────┬──────┘
                    ▼
               PostgreSQL

────────────────────────────────

Prometheus ← Metrics

Grafana ← Dashboards

Jaeger ← Traces

DLQ ← Failed Messages