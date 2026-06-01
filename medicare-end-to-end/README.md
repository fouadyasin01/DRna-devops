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
* Redis-based alert deduplication
* Slack and PagerDuty integrations
* Automated remediation workflows
* Horizontal Pod Autoscaling (HPA)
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

## Observability & Automated Remediation

![Observability Architecture](docs/images/observability-architecture.png)

Prometheus, Grafana, Loki, PagerDuty, Slack and a custom Alert Processor provide end-to-end monitoring and automated remediation capabilities.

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

#  Observability

## Monitoring

- Prometheus
- Grafana Dashboards
- HPA Monitoring

## Logging

- Loki centralized logging

## Alerting

- Slack notifications
- PagerDuty escalation

## Automated Remediation

Custom alert processor capable of enriching alerts and executing remediation workflows.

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

