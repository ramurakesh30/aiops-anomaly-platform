# AIOps Anomaly Detection Platform

A production-style AIOps platform built with FastAPI, Kafka, Redis, PostgreSQL, Machine Learning, Prometheus, Grafana, OpenTelemetry, and Jaeger.

The platform ingests infrastructure metrics, performs feature engineering, detects anomalies using machine learning, generates alerts, persists them, and provides complete observability through metrics, logs, traces, and dashboards.

---

## Architecture Overview

```text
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

---------------------------------------------------

Prometheus  ← Metrics
Grafana     ← Dashboards
Jaeger      ← Distributed Tracing
DLQ         ← Failed Events
```

---

## Features

### Event-Driven Architecture

* Apache Kafka (KRaft Mode)
* Asynchronous microservices
* Decoupled processing pipeline
* Consumer retry handling
* Dead Letter Queue (DLQ)

### Feature Engineering

Generated features include:

* CPU / Memory Ratio
* Resource Pressure Score
* Derived infrastructure metrics

### Machine Learning

Isolation Forest based anomaly detection.

Detects:

* CPU spikes
* Memory spikes
* Disk anomalies
* Resource saturation patterns

### Caching

Redis used for:

* Fast feature retrieval
* Reduced recomputation
* Low latency access

### Alert Management

Alert Service:

* Consumes anomaly events
* Persists alerts to PostgreSQL
* Exposes alert metrics

### Observability

Prometheus Metrics

* API Requests
* Feature Events
* Anomalies Detected
* Alerts Generated
* DLQ Events

Grafana Dashboards

* Request Volume
* Anomaly Trends
* Alert Trends
* DLQ Monitoring

Distributed Tracing

* OpenTelemetry
* Jaeger

### Reliability

* Kafka retry logic
* DLQ topic
* Health checks
* Correlation IDs
* Service startup recovery

### CI/CD

GitHub Actions:

* Automated testing
* Ruff linting
* Docker build validation

---

## Technology Stack

| Layer               | Technology     |
| ------------------- | -------------- |
| API                 | FastAPI        |
| Messaging           | Kafka (KRaft)  |
| Cache               | Redis          |
| Database            | PostgreSQL     |
| ML                  | Scikit-Learn   |
| Monitoring          | Prometheus     |
| Dashboards          | Grafana        |
| Tracing             | OpenTelemetry  |
| Trace Visualization | Jaeger         |
| Migrations          | Alembic        |
| CI/CD               | GitHub Actions |
| Containerization    | Docker         |

---

## Repository Structure

```text
aiops-platform/

├── services/
│
│   ├── metrics-api/
│   ├── feature-processor/
│   ├── ml-service/
│   ├── alert-service/
│   └── dlq-monitor/
│
├── load-tests/
│
├── migrations/
│
├── docs/
│   ├── architecture.md
│   ├── tradeoffs.md
│   └── interview-guide.md
│
├── .github/
│   └── workflows/
│
├── docker-compose.yml
│
└── README.md
```

---

## Local Setup

### Clone Repository

```bash
git clone <repository-url>

cd aiops-platform
```

### Start Platform

```bash
docker compose up --build
```

Services:

| Service           | URL                    |
| ----------------- | ---------------------- |
| Metrics API       | http://localhost:8000  |
| Feature Processor | http://localhost:8001  |
| ML Service        | http://localhost:8002  |
| Alert Service     | http://localhost:8003  |
| Prometheus        | http://localhost:9090  |
| Grafana           | http://localhost:3000  |
| Jaeger            | http://localhost:16686 |

---

## Test the Platform

### Submit Metric

```bash
curl -X POST http://localhost:8000/metrics \
-H "Content-Type: application/json" \
-d '{
  "host":"server-1",
  "cpu":90,
  "memory":60,
  "disk":30
}'
```

### Generate Anomaly

```bash
curl -X POST http://localhost:8000/metrics \
-H "Content-Type: application/json" \
-d '{
  "host":"server-1",
  "cpu":500,
  "memory":500,
  "disk":500
}'
```

---

## Database Migrations

Create Migration

```bash
alembic revision --autogenerate -m "migration_name"
```

Apply Migration

```bash
alembic upgrade head
```

Rollback

```bash
alembic downgrade -1
```

---

## Prometheus Metrics

Examples:

```text
metrics_api_requests_total

feature_events_total

anomalies_detected_total

alerts_generated_total

dlq_events_total

request_latency_seconds
```

---

## Distributed Tracing

Jaeger UI:

```text
http://localhost:16686
```

Tracked Operations:

* ingest_metric
* generate_features
* predict_anomaly
* persist_alert

---

## Dead Letter Queue

Failed messages are automatically redirected to:

```text
metrics.raw.dlq
```

DLQ events are:

* Counted in Prometheus
* Visible in Grafana
* Available for replay

---

## Correlation IDs

Every request receives a unique:

```text
request_id
```

The ID is propagated through:

```text
Metrics API
    ↓
Feature Processor
    ↓
ML Service
    ↓
Alert Service
```

allowing complete request traceability.

---

## CI/CD Pipeline

GitHub Actions pipeline validates:

```text
✓ Unit Tests

✓ Ruff Linting

✓ Docker Build Validation
```

on every push and pull request.

---

## Scalability

The platform supports horizontal scaling through Kafka consumer groups.

Examples:

```text
feature-processor × N

ml-service × N

alert-service × N
```

allowing increased throughput without architectural changes.

---

## Future Improvements

* Kubernetes Deployment
* Helm Charts
* ArgoCD
* Model Registry
* Feature Store
* Advanced Alert Routing
* Multi-Region Kafka
* AWS EKS Deployment
* IRSA Integration
* Vector Database for Incident Search

---

## Key Engineering Decisions

### Why Kafka?

* High throughput
* Decoupled architecture
* Event replay
* DLQ support

### Why Redis?

* Low latency
* Reduced database load
* Fast feature access

### Why Isolation Forest?

* Unsupervised learning
* No labeled data required
* Lightweight inference

### Why PostgreSQL?

* Reliable persistence
* Strong consistency
* Flexible querying

```
```
