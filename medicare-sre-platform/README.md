# MediCare+ SRE Platform

> Enterprise-grade Kubernetes SRE platform implementing SLO engineering, burn-rate alerting, automated remediation, incident enrichment, GitOps delivery, and operational automation across multi-environment Kubernetes workloads.

---

# Overview

MediCare+ is a production-style Site Reliability Engineering platform designed to simulate how modern SRE teams operate large-scale cloud-native systems.

The platform combines:

- SLO-driven observability
- Burn-rate alerting
- Error budget monitoring
- GitOps delivery
- Incident enrichment
- Automated remediation
- Kubernetes operational automation
- Security-focused CI/CD workflows

Rather than focusing only on infrastructure provisioning, the project emphasizes operational reliability engineering and real-world incident response automation.

---

### Platform Architecture Overview

The platform combines GitOps delivery, SLO-driven observability, alert enrichment, incident routing, and automated remediation workflows across multiple Kubernetes environments.

![Architecture Overview](./screenshots/architecture-sre.png)


# Core Platform Capabilities

## Reliability Engineering

Implemented production-style Service Level Objectives (SLOs) and Service Level Indicators (SLIs) for proactive reliability monitoring.

The platform continuously tracks:

- Availability SLI
- Availability Burn Rate
- Availability Error Budget Remaining
- Latency SLI (P95)
- Latency Burn Rate
- Latency Error Budget Remaining
- Memory Saturation SLI

This enables proactive detection of reliability degradation before full outages occur.

---

## Multi-Environment Operations

Unified operational visibility was implemented across:

- Development
- Staging
- Production

The monitoring stack includes:

- Prometheus
- Grafana
- Loki
- Promtail

---

## Intelligent Incident Processing

Built a custom FastAPI-based alert processing platform capable of:

- Receiving Grafana webhooks
- Enriching incidents using Loki logs
- Deduplicating incidents using Redis
- Routing alerts dynamically by severity
- Sending enriched Slack notifications
- Triggering automated remediation workflows

---

# Platform Architecture

```text
Terraform
    ↓
Kubernetes Cluster
    ↓
Helm Deployments
    ↓
Prometheus + Loki + Grafana
    ↓
Alert Processing Platform
    ↓
Slack Incident Routing
    ↓
Automated Runbook Execution
```

---

# GitOps Platform Operations

The platform is continuously reconciled using ArgoCD GitOps workflows across all Kubernetes environments.

The GitOps layer manages:

- Continuous reconciliation
- Declarative Kubernetes delivery
- Helm-based application deployment
- Drift correction
- Monitoring stack deployments
- Alert processor delivery automation
- Multi-environment synchronization

The platform currently manages 17 continuously reconciled Kubernetes applications.

![ArgoCD Applications Part 1](./screenshots/argocd-applications-part-1.jpeg)

![ArgoCD Applications Part 2](./screenshots/argocd-applications-part-2.jpeg)

Demonstrates:

- Multi-application GitOps deployment
- Alert processor continuous delivery
- Monitoring stack reconciliation
- Healthy/Synced operational workloads
- Environment-based workload management
- Production-style Kubernetes platform operations

---

# Alert Processor CI/CD Pipeline

Implemented a dedicated GitHub Actions pipeline for the alert-processor service focused on secure container delivery and GitOps deployment automation.

Pipeline capabilities include:

- Docker image builds
- Trivy vulnerability scanning
- GitHub Container Registry publishing
- Automated Helm image tag promotion
- GitOps deployment reconciliation
- Continuous delivery for the alert-processor platform

![Alert Processor CI Pipeline](./screenshots/alert-processor-ci-pipeline.jpeg)

![GitOps Image Tag Promotion](./screenshots/gitops-image-promotion.jpeg)

Demonstrates:

- Successful end-to-end CI execution
- Integrated Trivy security scanning
- Automated image publishing to GHCR
- Automated Helm values updates
- GitOps deployment promotion
- Declarative Kubernetes delivery workflows

---

# CI/CD Security Enforcement

Container images are blocked from deployment when:

```text
CRITICAL vulnerabilities are detected
```

using Trivy security scanning integrated directly into the CI pipeline.

This enforces security validation before production delivery.

---

# Grafana SLO Engineering Dashboard

The platform includes a production-style Grafana dashboard focused on reliability engineering and operational visibility across development, staging, and production environments.

The dashboard tracks:

- Availability SLI
- Availability Burn Rate
- Availability Error Budget Remaining
- Latency SLI (P95)
- Latency Burn Rate
- Latency Error Budget Remaining
- Memory Saturation SLI

Grafana assets are version-controlled inside:

```text
grafana/
```

Including:

```text
grafana/dashboards/medicare-slo-dashboard.json
grafana/alerting/alert-rules.yaml
```

![Dashboard Part 1](./screenshots/dashboard-part-1.jpeg)

![Dashboard Part 2](./screenshots/dashboard-part-2.jpeg)

Demonstrates:

- SLO-driven observability
- Burn-rate alerting visibility
- Error budget tracking
- P95 latency analysis
- Saturation monitoring
- Multi-environment operational telemetry
- Reliability-focused operational engineering

---

# Incident Automation Pipeline

The platform processes operational incidents in real time using an automated reliability workflow.

```text
Grafana Alert
      ↓
Webhook Receiver
      ↓
Loki Enrichment
      ↓
Redis Deduplication
      ↓
Severity Routing
      ↓
Slack Notification
      ↓
Automated Runbook Trigger
```

---

# Automated Remediation with Safety Guardrails

Implemented operational remediation automation for Kubernetes CrashLoopBackOff incidents.

The remediation workflow includes:

- Namespace safety validation
- Protected namespace filtering
- Dry-run execution
- Audit visibility
- Controlled operational execution

Protected namespaces include:

```text
kube-system
monitoring
argocd
```

This prevents unsafe remediation against critical cluster infrastructure.

---

# Loki-Based Incident Enrichment

Incidents are automatically enriched using operational logs retrieved from Loki.

Example enrichment:

```text
ERROR: database connection failed
```

This provides immediate operational context directly inside incident notifications and reduces investigation time during incidents.

---

# Redis-Based Deduplication

Implemented fingerprint-based suppression using Redis to prevent:

- Alert storms
- Duplicate notifications
- Repeated remediation execution
- Operational feedback loops

---

# Slack Incident Routing

The platform routes incidents dynamically based on operational severity.

Critical incidents trigger:

- PagerDuty-style escalation behavior
- Slack notification delivery
- Automated remediation execution

Slack alerts include:

- Alert metadata
- Environment context
- Namespace
- Severity
- Silence URLs
- Loki enrichment
- Remediation metadata
- Operational telemetry

---

---

# Kubernetes CrashLoopBackOff Incident

![CrashLoopBackOff Alert](./screenshots/slack-crashloop-alert.jpeg)

Demonstrates:

- Kubernetes incident detection
- Loki enrichment
- Automated remediation triggering
- Reliability-focused operational workflows


# Availability Burn Rate Incident

![Availability Burn Rate Alert](./screenshots/slack-availability-alert.jpeg)

Demonstrates:

- SLO burn-rate detection
- Error budget consumption monitoring
- Operational incident routing
- Multi-environment reliability tracking
- Loki enrichment

---

# Automated Runbook Execution

![Runbook Execution](./screenshots/runbook-execution.jpeg)

Demonstrates:

- Webhook-triggered remediation
- Kubernetes operational automation
- Safety validation
- Dry-run execution pipelines

---

# Loki-Enriched Operational Logs

![Remediation Logs Terminal](./screenshots/remediation-logs-terminal.png)

![Remediation Logs Slack](./screenshots/remediation-logs-slack.png)

Demonstrates:

- Loki log enrichment
- Incident correlation
- Operational telemetry visibility
- Automated remediation orchestration

---

# Repository Structure

```text
├── terraform/                     # Infrastructure as Code (source of truth)
│   ├── root/                      # Centralized Terraform configuration
│   ├── environments/              # Environment-specific Terraform variables
│   └── modules/                   # Reusable Terraform modules
│
├── helm/                          # Helm charts for platform services
│   ├── medicare-portal/
│   ├── medicare-messaging/
│   ├── monitoring/
│   ├── mysql/
│   └── alert-processor/
│
├── argocd/                        # GitOps applications and ApplicationSets
│
├── alert-processor/               # FastAPI incident automation platform
│   ├── routes/                    # Grafana webhook ingestion
│   ├── services/                  # Enrichment, routing, deduplication
│   └── runbooks/                  # Automated remediation workflows
│
├── grafana/                       # Version-controlled Grafana assets
│   ├── dashboards/                # Exported dashboard JSON definitions
│   │   └── medicare-slo-dashboard.json
│   │
│   └── alerting/                  # Grafana Unified Alerting assets
│       └── alert-rules.yaml
│
├── ansible/                       # Operational remediation playbooks
│
└── screenshots/                   # Dashboard, alerting, and remediation screenshots
```

---

# Version-Controlled Grafana Assets

## Dashboard Export

```text
grafana/dashboards/medicare-slo-dashboard.json
```

Contains the exported Grafana SLO dashboard configuration including:

- Availability SLI
- Availability Burn Rate
- Availability Error Budget Remaining
- Latency SLI (P95)
- Latency Burn Rate
- Latency Error Budget Remaining
- Memory Saturation SLI

## Alert Rules

```text
grafana/alerting/alert-rules.yaml
```

Contains Grafana Unified Alerting rules for:

- Availability burn-rate alerting
- CrashLoopBackOff detection
- Latency threshold monitoring
- Operational remediation workflows

This makes the observability stack reproducible, portable, and GitOps-friendly.

---

# Technologies Used

- Kubernetes
- Python
- FastAPI
- Terraform
- Helm
- ArgoCD
- Prometheus
- Grafana
- Loki
- Redis
- Docker
- GitHub Actions
- Trivy
- Ansible

---

# Engineering Areas Demonstrated

- Site Reliability Engineering
- Kubernetes Operations
- SLO Engineering
- Burn-Rate Alerting
- Error Budget Management
- Incident Enrichment
- Automated Remediation
- Operational Guardrails
- GitOps
- Infrastructure as Code
- CI/CD Security
- Observability Engineering
- Reliability Automation
