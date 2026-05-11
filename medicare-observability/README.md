# MediCare+ Observability & Monitoring Platform

## Production-Grade Kubernetes Observability with Prometheus, Grafana, GitOps, and Custom Metrics

Designed and implemented a complete observability platform for **MediCare+**, a Kubernetes-based healthcare application composed of multiple services.

This project demonstrates practical DevOps engineering focused on reliability, visibility, scalability, release safety, and continuous improvement.

---

# Executive Summary

Built an end-to-end observability platform for MediCare+ with:

- Prometheus multi-target metrics collection
- Grafana dashboard suite
- Kubernetes node and pod monitoring
- Application latency / request / error visibility
- Business KPI dashboards
- Custom Python Prometheus exporter
- GitOps delivery with Argo CD
- Argo Rollouts strategies (Blue/Green + Canary)
- Dashboard-as-Code via versioned JSON
- Metrics-driven resource validation

---

# Platform Architecture

```text
Users
  ↓
MediCare+ Services
  ├── medicare-portal
  └── messaging-service

Kubernetes Cluster
  ↓
Observability Layer
  ├── Prometheus
  ├── Node Exporter
  ├── kube-state-metrics
  ├── kubelet / cAdvisor
  ├── Custom Python Exporter
  └── Grafana

Delivery Layer
  ├── Argo CD
  └── Argo Rollouts

Logs Layer
  └── Loki + Promtail
```

---

# Technology Stack

| Category | Tools |
|---|---|
| Container Platform | Kubernetes |
| Monitoring | Prometheus |
| Visualization | Grafana |
| GitOps | Argo CD |
| Progressive Delivery | Argo Rollouts |
| Node Metrics | Node Exporter |
| Kubernetes Metrics | kube-state-metrics |
| Container Metrics | cAdvisor / kubelet |
| Logging | Loki + Promtail |
| Custom Instrumentation | Python |
| Version Control | Git + GitHub |

---

# Persistent Storage Architecture

To improve durability and preserve operational data, PersistentVolumeClaims (PVCs) were configured for stateful monitoring components.

| Component | PVC Purpose |
|---|---|
| Prometheus | Retains historical metrics and time-series data across pod restarts or upgrades |
| Grafana | Preserves dashboards, data sources, and UI configuration |
| Loki | Stores log data for centralized retention and querying |

## Operational Value

- Prevents data loss during pod recreation
- Preserves observability history
- Maintains dashboards and configuration state
- Retains centralized application logs
- Improves production readiness of the monitoring stack

## Validation

Healthy PVC bindings confirmed in the monitoring namespace.

![Monitoring PVCs](docs/screenshots/pvc-monitoring.jpeg)

---

# Prometheus Targets

All critical targets were configured and validated healthy (`UP`).

| Job | Purpose |
|---|---|
| prometheus | Self monitoring |
| node-exporter | Node CPU, memory, disk, network |
| kube-state-metrics | Kubernetes object state |
| kubelet-cadvisor | Real pod/container CPU and memory |
| medicare-portal | Application metrics |
| messaging-service | Application metrics |
| medicare-exporter | Custom exporter metrics |

![Prometheus Targets 1](docs/screenshots/prometheus-targets1.jpeg)
![Prometheus Targets 2](docs/screenshots/prometheus-targets2.jpeg)
![Prometheus Targets 3](docs/screenshots/prometheus-targets3.jpeg)
![Prometheus Targets 4](docs/screenshots/prometheus-targets4.jpeg)

---

# Grafana Dashboards

## 1. MediCare+ Infrastructure Overview

Real-time Kubernetes infrastructure visibility.

- Node uptime
- Node CPU utilization
- Node memory utilization
- Disk usage
- Network throughput
- Pod restarts
- Pod CPU usage
- Pod memory usage

![Infrastructure Dashboard 1](docs/screenshots/infrastructure-dashboard1.jpeg)
![Infrastructure Dashboard 2](docs/screenshots/infrastructure-dashboard2.jpeg)

---

## 2. MediCare+ Application Performance

Focused on service health and user experience.

- Request rate
- Error rate
- Average latency
- Database activity
- Portal vs Messaging comparison

![Application Performance Dashboard](docs/screenshots/application-dashboard.jpeg)


---

## 3. MediCare+ Business Insights

Engineering metrics translated into business KPIs.

- Daily new patients
- Patient records viewed
- Daily messages created
- Total platform activity

![Business Insights Dashboard](docs/screenshots/business-dashboard.jpeg)

---

## 4. MediCare+ Custom Exporter Metrics

Custom Python exporter built for Prometheus instrumentation practice.

- Total requests
- Request rate/sec
- Active sessions
- P95 response time

Note: This dashboard uses simulated learning data. Other dashboards rely on real infrastructure and application metrics.

![Custom Exporter Dashboard](docs/screenshots/custom-exporter-dashboard.jpeg)

---

# GitOps & Progressive Delivery

Application and monitoring resources are managed declaratively through Git and synchronized with Argo CD.

## Deployment Strategies

- **medicare-portal** → Blue/Green rollout
- **messaging-service** → Canary rollout

## Benefits

- Safer releases
- Automated sync
- Easy rollback
- Version-controlled infrastructure

## Argo CD Applications

Healthy and synced workloads across platform and monitoring services.

![Argo CD Applications 1](docs/screenshots/argocd-applications1.jpeg)
![Argo CD Applications 2](docs/screenshots/argocd-applications2.jpeg)

---

# Data-Driven Resource Optimization

Live Prometheus target health and Grafana infrastructure metrics were reviewed continuously to validate exporter availability, workload health, and resource efficiency.

Observed usage patterns showed healthy and stable allocations with no immediate need for adjustments.

## Demonstrated Skills

- Requests vs Limits understanding
- Capacity planning
- Cost efficiency awareness
- Exporter health validation
- Metrics-driven decisions
- Multi-node Kubernetes monitoring

---

# Repository Structure

```text
custom-exporter/                # Custom Python Prometheus exporter + tests

grafana/
  dashboards/                  # Dashboard-as-Code exports
    application/              # Application performance dashboards
    business/                 # Business KPI dashboards
    custom-exporter/          # Exporter dashboards
    infrastructure/           # Cluster / node / pod dashboards

medicare-app/
  medicare-portal/            # Flask patient portal
  messaging-service/          # Messaging microservice

medicare-gitops/
  apps/
    db/                       # MySQL workloads
    gateway/                  # Gateway API routing
    messaging/                # Canary rollout service
    monitoring/               # Prometheus + Grafana + exporters
    portal/                   # Blue/Green rollout service

  argocd/
    applications/             # Argo CD applications

  clusters/
    dev/                      # Cluster bootstrap manifests

  infrastructure/             # Shared namespaces / gatewayclass
```

---

# Engineering Challenges Solved

- Prometheus scrape tuning
- PromQL query refinement
- kube-state-metrics vs cAdvisor separation
- GitOps manifest conflicts
- Git history cleanup with rebase
- Metrics consistency across services
- Multi-service observability design

---

# Skills Demonstrated

- Kubernetes Operations
- Monitoring & Observability
- GitOps Delivery
- Progressive Delivery
- Troubleshooting
- Performance Analysis
- Capacity Planning
- PromQL / Grafana
- Python Instrumentation
- Kustomize

---

# Final Result

MediCare+ was transformed into a measurable, debuggable, scalable platform with production-grade observability, safer deployments, and actionable operational insight.

This project demonstrates the ability to build, monitor, release, and continuously improve modern cloud-native systems.

