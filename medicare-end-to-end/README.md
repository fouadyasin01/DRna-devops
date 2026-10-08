#  MediCare+ Enterprise Platform

> Production-grade cloud-native platform on Azure demonstrating Infrastructure as Code, GitOps, Progressive Delivery, Security, Observability, and Automated Operations.

## Executive Summary

MediCare+ is a self-managed Kubernetes platform running on Azure and engineered to showcase modern Platform Engineering, DevOps, Site Reliability Engineering (SRE), and Cloud-Native operational practices.

The platform hosts three interconnected microservices:

* **Medicare Portal** – Primary healthcare application serving patient-related workflows and business operations.
* **Messaging Service** – Event-driven service responsible for notifications and asynchronous communication.
* **Alert Processor** – Custom operational service that enriches alerts, performs Redis-based deduplication, correlates logs from Loki, routes incidents to Slack and PagerDuty, and executes automated remediation workflows.

The platform uses a MySQL StatefulSet architecture:

* Development: Single MySQL Primary
* Staging: Single MySQL Primary
* Production: MySQL Primary + Replica

the database traffic is optimized using read/write separation:

* Write operations are directed to the Primary instance.
* Read operations can be served by both the Primary and Replica instances.

The platform implements:

* Infrastructure as Code using Terraform and Ansible
* GitOps delivery with Argo CD
* Progressive Delivery with Argo Rollouts
* Blue/Green deployments in Development
* Canary deployments in Staging
* Canary + Prometheus Analysis in Production
* Automatic rollback protection
* Supply-chain security with Trivy, SBOMs, Cosign, and Kyverno
* Vault + External Secrets Operator
* Prometheus, Grafana, and Loki observability stack
* Horizontal Pod Autoscaling (HPA)
* Kubecost cost allocation and cost governance
* Redis-based alert deduplication
* Slack and PagerDuty integrations
* Automated remediation workflows
* Kubernetes Gateway API for ingress management
* Namespace isolation, Network Policies, and Pod Security Standards

This project was designed to simulate a real-world enterprise platform by combining infrastructure provisioning, application delivery, observability, security, and operational automation into a complete Dev → Staging → Production deployment workflow.


#  Platform Architecture

## Infrastructure as Code Architecture

![Infrastructure Architecture](docs/images/terraform-ansible-workflow.png)

Terraform provisions Azure infrastructure while Ansible bootstraps and hardens the Kubernetes cluster. Platform resources are managed through Terraform and GitOps workflows.

---

## Secrets Management Architecture

![Vault ESO Architecture](docs/images/vault-eso-workflow.png)

HashiCorp Vault acts as the centralized secrets manager while External Secrets Operator synchronizes secrets securely into Kubernetes namespaces.

---

## Development Delivery Workflow

![Development Workflow](docs/images/dev-pipeline.png)

Development deployments use GitHub Actions, GitOps and Argo Rollouts Blue/Green deployments.

---

## Staging Promotion Workflow

![Staging Workflow](docs/images/staging-pipeline.png)

Staging validates signed artifacts using Canary deployments before production promotion.

---

## Production Promotion Workflow

![Production Workflow](docs/images/prod-workflow.png)

Production promotions include approval gates, GitOps synchronization, Prometheus analysis and automatic rollback protection.

---

# Observability, SRE & Automated Operations

The MediCare+ platform implements a complete observability ecosystem covering infrastructure monitoring, application performance monitoring, business metrics, autoscaling analysis, SLO monitoring, alert enrichment and automated remediation.

The platform combines:

- Prometheus metrics collection
- Grafana dashboards and alerting
- Loki centralized logging
- Redis alert deduplication
- Custom Alert Processor
- Slack notifications
- PagerDuty escalation
- Automated Kubernetes remediation workflows

---

## Observability Architecture

![Observability Architecture](docs/images/observability-architecture.png)

The Alert Processor enriches Grafana alerts with contextual metadata and Loki logs before routing notifications or triggering remediation workflows.


---

#  Environment Strategy

| Environment | Deployment Strategy | Purpose |
|------------|--------------------|---------|
| Development | Blue/Green | Feature validation |
| Staging | Canary | Pre-production validation |
| Production | Canary + Prometheus Analysis | Safe production releases |

---



#  Development Environment Evidence (Blue/Green)

## 00 - Application Change

![Dev](docs/screenshots/00-dev-portal-ui-change-before-deployment.png)

## 01 - CI Pipeline Success

![Dev](docs/screenshots/01-dev-pipeline-success.jpeg)

## 02 - Secure Build Pipeline

![Dev](docs/screenshots/02-dev-pipeline-success.jpeg)

## 03 - Immutable GitOps Update

![Dev](docs/screenshots/03-gitops-immutable-image-update.jpeg)

## 04 - Preview Environment

![Dev](docs/screenshots/04-blue-green-preview-environment.png)

## 05 - Active Environment

![Dev](docs/screenshots/05-blue-green-active-environment.png)

## 06 - Rollout Awaiting Promotion

![Dev](docs/screenshots/06-dev-blue-green-rollout-pending-promotion.jpeg)

## 07 - Blue/Green Promotion Success

![Dev](docs/screenshots/07-argo-rollouts-blue-green-promotion-success.png)

## 08 - Deployment Verification

![Dev](docs/screenshots/08-dev-deployment-verification.png)

---

#  Staging Environment Evidence (Canary)

## 09 - Staging Promotion Trigger

![Staging](docs/screenshots/09-staging-tag-promotion-trigger.png)

## 10 - Staging Pipeline Success

![Staging](docs/screenshots/10-staging-pipeline-success.jpeg)

## 11 - Cosign Verification & Promotion

![Staging](docs/screenshots/11-staging-cosign-verification-and-promotion.jpeg)

## 12 - Immutable Digest Promotion

![Staging](docs/screenshots/12-staging-immutable-image-promotion.jpeg)

## 13 - Canary Rollout Success

![Staging](docs/screenshots/13-staging-canary-rollout-success.jpeg)

## 14 - Deployment Verification

![Staging](docs/screenshots/14-staging-deployment-verification.png)

---

#  Production Environment Evidence (Canary + Prometheus Analysis)

## 15 - Production Promotion Trigger

![Production](docs/screenshots/15-production-tag-promotion-trigger.png)

## 16 - Production Pipeline Success

![Production](docs/screenshots/16-production-pipeline-success.jpeg)

## 17 - Promotion Branch & PR Creation

![Production](docs/screenshots/17-production-pipeline-and-pr-creation.jpeg)

## 18 - Production Promotion Pull Request

![Production](docs/screenshots/18-production-promotion-pr-created.jpeg)

## 19 - Argo CD Sync & Canary Start

![Production](docs/screenshots/19-production-argocd-sync-and-canary-start.jpeg)

## 20 - Canary Rollout Dashboard

![Production](docs/screenshots/20-production-canary-rollout-dashboard.jpeg)

## 21 - Prometheus Analysis Success

![Production](docs/screenshots/21-production-prometheus-analysis-success.png)

## 22 - Canary Rollout CLI Status

![Production](docs/screenshots/22-production-canary-rollout-cli-status.png)

## 23 - Production Verification

![Production](docs/screenshots/23-production-portal-verification.png)

---
# Platform Provisioning & GitOps Evidence

## Azure Infrastructure Provisioning

Terraform provisions:

- Resource Groups
- Virtual Network
- Subnets
- Network Security Groups
- Public IPs
- Linux Virtual Machines

![Terraform Infrastructure](docs/screenshots/terraform-azure-resources.png)

## Configuration Management & Cluster Bootstrapping

Ansible automates:

- Operating System Configuration
- SSH Hardening
- K3s Installation
- Argo CD Installation
- Argo Rollouts Installation
- NGINX Gateway Fabric Installation

### SSH Hardening

![SSH Hardening](docs/screenshots/ansible-1.png)

### K3s Cluster Installation

![K3s Installation](docs/screenshots/ansible-2.png)

### Platform Components Installation

![Platform Installation](docs/screenshots/ansible-3.png)

### Argo CD & Gateway Installation & Argo Rollouts

![ArgoCD Installation](docs/screenshots/platform-conf-ansible-1.png)

![Platform Configuration](docs/screenshots/platform-conf-ansible-2.png)


## GitOps Platform State

All platform and application components are managed through Argo CD and continuously reconciled from Git.

### Argo CD Applications

The platform currently manages 21 Argo CD applications across Development, Staging, and Production environments.

These applications include business services, data services, observability tooling, security controls, networking resources, and platform components.

![ArgoCD Applications](docs/screenshots/argocd-apps-1.png)

![ArgoCD Applications](docs/screenshots/argocd-apps-2.png)

---


#  Security Controls

## Supply Chain Security

- Trivy vulnerability scanning
- Software Bill of Materials (SBOM)
- Cosign image signing
- Immutable image digests
- Kyverno admission enforcement

## Runtime Security

- Pod Security Standards (Restricted)
- RBAC controls
- Namespace isolation
- Network Policies

## Secrets Management

- HashiCorp Vault
- External Secrets Operator
- Namespace-scoped secret synchronization

---

# Observability

## Monitoring Dashboards

The platform provides multiple Grafana dashboards targeting different operational domains.

## Service Level Objectives (SLO)

The platform implements SRE-inspired Service Level Objectives and Error Budget monitoring.

### Availability SLO

Target:

99.9% Availability

### Latency SLO

Target:

95% of requests below 500ms

### Metrics

- Availability SLI
- Availability Error Budget
- Availability Burn Rate
- Latency SLI (P95)
- Latency Error Budget
- Latency Burn Rate
- Memory Saturation SLI

![SLO Dashboard](docs/screenshots/slo-dashboard-1.jpeg)
![SLO Dashboard](docs/screenshots/slo-dashboard-2.jpeg)

## Horizontal Pod Autoscaling Dashboard

Dedicated dashboard validating Kubernetes autoscaling behavior.

### Metrics

- CPU Utilization
- Current Replicas
- Desired Replicas
- Scale-Up Events
- Scale-Down Events

![HPA Dashboard](docs/screenshots/hpa-dashboard.jpeg)


## Cost Optimization & Governance

Kubecost was integrated with the observability platform to provide cost visibility across Kubernetes namespaces and workloads. This enables resource consumption analysis, capacity planning, and cost governance across application, platform, monitoring, and security components.

### Namespace Cost Allocation

The following view demonstrates cost allocation across Kubernetes namespaces, including Development, Staging, Production, monitoring, and platform services.

![Kubecost Namespace Allocation](docs/screenshots/kubecost-namespace-allocation.jpeg)

### Workload Cost Allocation

The following views demonstrate workload-level cost allocation for business services, observability components, security tooling, and platform workloads.

#### Workload Allocation (Part 1)

![Kubecost Workload Allocation 1](docs/screenshots/kubecost-workload-allocation-1.jpeg)

#### Workload Allocation (Part 2)

![Kubecost Workload Allocation 2](docs/screenshots/kubecost-workload-allocation-2.jpeg)

### Key Findings

- Namespace-level cost allocation is available across Development, Staging, Production, monitoring, and platform environments.
- Workload-level cost visibility is available for application, observability, security, and platform components.
- Cost allocation data supports capacity planning, resource optimization, and future cost governance initiatives.

## Infrastructure Dashboard

Provides cluster-wide visibility into Kubernetes infrastructure health.

### Metrics

- Node Uptime
- CPU Utilization
- Memory Utilization
- Disk Utilization
- Network Throughput
- Pod Restart Monitoring

![Infrastructure Dashboard](docs/screenshots/infrastructure-dashboard-1.jpeg)
![Infrastructure Dashboard](docs/screenshots/infrastructure-dashboard-2.jpeg)


## Application Performance Dashboard

Provides visibility into service performance and user-facing behavior.

### Metrics

- Request Rate
- Error Rate
- Service Latency
- Database Query Throughput
- Read vs Write Operations

![Application Dashboard](docs/screenshots/application-dashboard.jpeg)

## Business Insights Dashboard

Tracks business-level platform KPIs.

### Metrics

- New Patients
- Patient Records Viewed
- Platform Activity
- Messaging Activity

![Business Dashboard](docs/screenshots/business-dashboard.jpeg)

---

# Alerting, Incident Management & Automated Remediation

Beyond dashboard visualization, the platform implements a complete incident management workflow that transforms monitoring signals into actionable operational responses.

Grafana Alerting continuously evaluates SLOs, infrastructure metrics, application performance indicators, and Kubernetes health signals.

When an incident is detected:

1. Grafana generates an alert
2. Alert Processor receives the webhook
3. Loki logs are retrieved and attached
4. Redis performs alert deduplication
5. Incident is enriched with metadata
6. Alert is routed to Slack and PagerDuty
7. Approved remediation runbooks can be executed automatically

This enables rapid incident detection, contextual alerting, and automated recovery for predefined failure scenarios.

## Alert Enrichment & Slack Notification

The Alert Processor enriches incidents with operational context before routing them to responders.

Enrichment includes:

- Namespace
- Environment
- Severity
- Alert fingerprint
- Loki log excerpts
- Incident summary
- Runbook metadata

The following example demonstrates a CrashLoopBackOff incident enriched with Loki logs and delivered to Slack.

![Slack Alert Enrichment](docs/screenshots/alert-enrichment-slack-notification.jpeg)

## Automated Runbook Execution

For approved incident types, the platform can automatically trigger remediation workflows.

Current automated remediation capabilities include:

- Pod restart automation
- Deployment restart workflows
- Kubernetes recovery procedures

The following example demonstrates a CrashLoopBackOff incident triggering an automated remediation runbook.

![Automated Runbook Execution](docs/screenshots/automated-runbook-execution.jpeg)


---

#  Technology Stack

**Cloud:** Azure

**Infrastructure:** Terraform, Ansible

**Kubernetes:** K3s, Helm

**GitOps:** Argo CD

**Progressive Delivery:** Argo Rollouts

**CI/CD:** GitHub Actions

**Security:** Trivy, SBOM, Cosign, Kyverno

**Secrets:** Vault, External Secrets Operator

**Observability:** Prometheus, Grafana, Loki

**Alerting:** Slack, PagerDuty

---

#  Key Achievements

✅ Self-managed Kubernetes platform on Azure

✅ Infrastructure as Code with Terraform and Ansible

✅ GitOps delivery with Argo CD

✅ Blue/Green deployments in Development

✅ Canary deployments in Staging

✅ Canary + Prometheus Analysis in Production

✅ Automatic rollback protection

✅ Supply-chain security implementation

✅ Centralized secrets management

✅ Full observability stack

✅ Automated remediation workflows

✅ Production-grade CI/CD pipelines

