# AIOps Platform

```mermaid
graph LR

MetricsAPI

MetricsAPI --> Kafka

Kafka --> FeatureProcessor

FeatureProcessor --> Redis

Redis --> MLService

MLService --> AlertService

AlertService --> PostgreSQL
```