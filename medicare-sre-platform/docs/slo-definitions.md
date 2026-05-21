# SLO Definitions

The MediCare+ platform implements SLO-based observability and proactive burn-rate alerting across development, staging, and production Kubernetes environments using Prometheus and Grafana.

---

# Availability SLO

## Objective

```text
99.9% uptime
```

## Measurement

Availability is calculated using:

```text
Successful HTTP requests / Total HTTP requests
```

HTTP 5xx responses are treated as failures.

The platform continuously tracks:

- Availability SLI
- Availability Burn Rate
- Availability Error Budget Remaining

using Grafana dashboards and Prometheus metrics.

---

# Latency SLO

## Objective

```text
95% of requests must complete within 500ms
```

## Measurement

Latency is measured using:

```text
flask_http_request_duration_seconds_bucket
```

with rolling P95 latency calculations.

The platform continuously tracks:

- Latency SLI (P95)
- Latency Burn Rate
- Latency Error Budget Remaining

across all MediCare+ environments.

---

# Burn-Rate Alerting

Implemented Grafana Unified Alerting rules include:

- Availability Fast Burn Critical
- Latency Burn Rate Critical
- Kubernetes CrashLoopBackOff

Burn-rate alerting allows the platform to detect accelerated error budget consumption before full SLO violations occur.

Critical alerts automatically trigger:

- Slack incident routing
- Loki log enrichment
- Redis-based deduplication
- Automated remediation workflows

---

# SLO vs SLA

SLOs are internal engineering reliability targets used to monitor operational health and system reliability.

SLAs are external business-facing service commitments made to users or customers.

The MediCare+ platform uses SLOs operationally to proactively detect reliability degradation before user-facing impact occurs.

---

# Dashboard Visibility

The Grafana dashboard provides operational visibility into:

- Availability SLI
- Availability Burn Rate
- Availability Error Budget Remaining
- Latency SLI (P95)
- Latency Burn Rate
- Latency Error Budget Remaining

across development, staging, and production environments.