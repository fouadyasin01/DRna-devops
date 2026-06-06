# Medicare Platform — Defense-in-Depth Security Architecture

## Platform Security Architecture

<p align="center">
  <img src="screenshots/platform-security-architecture.jpeg" width="1400"/>
</p>

<p align="center">
  <em>
    End-to-end DevSecOps and Kubernetes platform security architecture covering
    secure SDLC, GitOps delivery, workload hardening, secrets governance,
    observability, and Linux node security.
  </em>
</p>

---

# Secure Pull Request Validation Workflow

This workflow enforces pre-merge security validation and prevents vulnerable or unverified changes from being merged into the platform repositories.

---

# Kubernetes Platform Security Architecture

```text
Kubernetes Platform Runtime
   ├── Pod Security Standards (Restricted)
   ├── RBAC Least Privilege
   ├── Network Policies
   ├── Vault + External Secrets Operator
   ├── Runtime Workload Hardening
   ├── Namespace Isolation
   └── Observability Stack
          ├── Prometheus
          ├── Grafana
          └── Loki
   ↓
Vault Audit Logging
   ├── Secret Access Visibility
   ├── Authentication Traceability
   └── Compliance Evidence
   ↓
Linux Node Hardening (Ansible)
   ├── SSH Hardening
   ├── UFW Firewall
   ├── Password Policy Enforcement
   └── Idempotent Security Automation
```

The Kubernetes platform runtime enforces layered runtime security controls across workload isolation, secrets governance, network segmentation, observability, and Linux node hardening.

---

# Overview

This project focuses on transforming the Medicare platform into a hardened, production-oriented cloud-native platform using layered security controls across:

- Kubernetes workloads
- CI/CD pipelines
- GitOps delivery
- infrastructure governance
- container supply chain security
- secret management
- network segmentation
- Linux node hardening
- observability and incident response

The platform was reinforced using a defense-in-depth security architecture combining Kubernetes workload hardening, Vault centralized secrets management, Terraform Infrastructure-as-Code governance, GitOps operational workflows, Trivy supply chain security scanning, and Ansible node hardening.

---

# Security Architecture Layers

| Layer | Security Control |
|---|---|
| Source Control | GPG Signed Commits + Branch Protection |
| CI validation | GitHub Actions Security Gates |
| Supply Chain Security | Trivy Vulnerability Scanning |
| Artifact Integrity | CycloneDX SBOM Generation |
| Container Registry | GHCR Private Registry |
| GitOps | ArgoCD |
| Kubernetes Runtime Security | Pod Security Standards |
| Access Control | Kubernetes RBAC |
| Network Segmentation | Kubernetes Network Policies |
| Secret Governance | HashiCorp Vault + ESO |
| Infrastructure Governance | Terraform |
| Node Security | Ansible Hardening |
| Observability | Prometheus + Grafana + Loki |

---

# Repository Structure

```text
medicare-fort-knox/
├── alert-processor/                # FastAPI alert enrichment and incident routing service
├── medicare-portal/               # Main Medicare application service
├── messaging-service/             # Messaging and notification microservice
├── helm/                          # Helm charts for Kubernetes workloads
├── terraform/                     # Infrastructure-as-Code governance and security provisioning
├── security/                      # Security assets, reports, policies, SBOMs, and Vault resources
├── ansible-security-hardening/    # Linux node hardening automation
├── argocd/                        # GitOps applications and ApplicationSets
├── grafana/                       # Dashboards and alerting configuration
├── monitoring/                    # Observability stack resources
```

---

# Source Code & Git Workflow Security

## Implemented Controls

- GPG signed commits
- branch protection rules
- authenticated developer activity
- protected Git workflows
- immutable GitOps delivery process

### Security Outcome

Ensures source authenticity, commit integrity, and controlled deployment workflows.

---

# Continuous Integration (CI) & Supply Chain Security

(CI) workflow as a pre-merge security validation mechanism for :

- `medicare-portal`
- `messaging-service`
- `alert-processor`

## Implemented Controls

- GitHub Actions CI pipelines
- automated testing
- Docker image builds
- GHCR private registry integration
- Trivy vulnerability scanning
- CycloneDX SBOM generation
- security artifact uploads
- GitOps deployment workflows

---

## CI Security Validation Evidence

### Vulnerability Detection Before Remediation

<p align="center">
  <img src="screenshots/pipeline-before-remdiation.jpeg" width="1000"/>
</p>

### Security Validation After Remediation

<p align="center">
  <img src="screenshots/pipeline-after-remediation-1.jpeg" width="1000"/>
</p>

<p align="center">
  <img src="screenshots/pipeline-after-remediation-2.jpeg" width="1000"/>
</p>

### Security Outcome

- vulnerability visibility
- remediation validation
- continuous image security assessment
- supply chain risk reduction
- secure CI/CD enforcement

---

# SBOM Generation

## SBOM Artifacts

```text
security/sboms/
```

SBOMs were generated using CycloneDX to provide dependency visibility and software supply chain transparency.

### Security Outcome

- dependency visibility
- artifact traceability
- supply chain transparency
- improved vulnerability correlation

---

# Kubernetes Runtime Security

## RBAC Hardening

Implemented least-privilege access control using:

- ServiceAccounts
- Roles
- RoleBindings

Applications only receive the permissions strictly required.

---

## Pod Security Standards (Restricted)

### Hardened Workloads

The platform workloads were hardened using:

- `runAsNonRoot`
- `allowPrivilegeEscalation: false`
- `seccompProfile: RuntimeDefault`
- dropped Linux capabilities
- StatefulSet hardening
- fsGroup configuration

### Namespace Enforcement

```bash
kubectl label namespace medicare-prod pod-security.kubernetes.io/enforce=restricted pod-security.kubernetes.io/warn=restricted pod-security.kubernetes.io/audit=restricted --overwrite
```

### Restricted Namespace Validation

<p align="center">
  <img src="screenshots/pss-restricted-namespace.jpeg" width="1000"/>
</p>

### Blocked Insecure Workload

<p align="center">
  <img src="screenshots/blocked-insecure-pod.jpeg" width="1000"/>
</p>

### Security Outcome

Restricted Pod Security Standards prevent insecure workloads from running inside the cluster.

---

# Network Security

Zero-trust networking was implemented using Kubernetes Network Policies.

```text
security/network-policies/
```

## Network Policies Validation

<p align="center">
  <img src="screenshots/network-policies.jpeg" width="1000"/>
</p>

### Security Controls

- default deny ingress/egress
- DNS egress allow rules
- application-to-database restrictions
- gateway-to-service isolation
- MySQL replication segmentation
- pod-to-pod isolation

### Security Outcome

Zero-trust traffic enforcement inside the Kubernetes cluster.

---

# Centralized Secrets Management

The platform integrates centralized secrets governance using:

- HashiCorp Vault
- External Secrets Operator
- Kubernetes authentication backend
- audit logging
- environment-specific secrets

## Vault Structure

```text
security/vault/
```

## Secret Flow Architecture

```text
Vault
   ↓
External Secrets Operator
   ↓
Kubernetes Secret
   ↓
Application Pods
```

## External Secrets Synchronization

<p align="center">
  <img src="screenshots/external-secrets-sync.jpeg" width="1000"/>
</p>

## Vault Audit Logging & Secret Access Visibility

<p align="center">
  <img src="screenshots/audit-vault-access.jpeg" width="1000"/>
</p>

Vault audit logging was enabled to provide full visibility into:
- who accessed secrets
- which authentication method was used
- requested secret paths
- performed operations
- access timestamps

### Security Outcome

- no hardcoded credentials
- centralized secret governance
- Kubernetes-native secret synchronization
- auditable secret access

---

# Terraform Infrastructure Governance

Infrastructure governance was implemented using Terraform.

## Implemented Controls

- modular Terraform architecture
- environment-specific tfvars
- environment-specific state files
- Terraform-managed Vault policies
- Terraform-managed Kubernetes RBAC
- Terraform-managed Vault auth roles
- Infrastructure-as-Code governance

## Terraform Governance Validation

<p align="center">
  <img src="screenshots/terraform-eso-policies-1.jpeg" width="1000"/>
</p>

<p align="center">
  <img src="screenshots/terraform-eso-policies-2.jpeg" width="1000"/>
</p>

### Security Outcome

- declarative security management
- repeatable infrastructure provisioning
- auditable infrastructure changes
- policy-driven governance

---

# Linux Node Hardening with Ansible

Kubernetes worker nodes were hardened using Ansible automation.

## Implemented Controls

- SSH root login disabled
- SSH password authentication disabled
- password policy enforcement
- UFW firewall hardening
- dedicated devops user creation
- idempotent playbook execution

```text
ansible-security-hardening/
```

## Linux Hardening Validation


<p align="center">
  <img src="screenshots/ansible-hardening-latest1.jpeg" width="1000"/>
</p>

<p align="center">
  <img src="screenshots/ansible-hardening-latest2.jpeg" width="1000"/>
</p>

## Proof of Ansible Idempotency

<p align="center">
  <img src="screenshots/prof-ansible-idempotency.jpeg" width="1000"/>
</p>

### Security Outcome

Consistent and repeatable Linux node hardening.


---

# Key Security Principles Demonstrated

## Least Privilege

Implemented through:

- RBAC roles
- Vault policies
- restricted workloads
- network isolation
- SSH hardening

---

## Defense in Depth

Security enforced across:

- source control
- CI workflow
- container images
- Kubernetes workloads
- cluster networking
- secret management
- infrastructure provisioning
- Linux hosts

---

## Infrastructure as Code

Security managed declaratively using:

- Terraform
- Helm
- Kubernetes manifests
- Ansible

---

## Zero Trust Networking

Implemented using:

- default deny policies
- explicit traffic rules
- service isolation
- namespace segmentation

---

# Technologies Used

| Category | Technologies |
|---|---|
| Container Orchestration | Kubernetes |
| GitOps | ArgoCD |
| CI Worflow | GitHub Actions |
| IaC | Terraform |
| Configuration Management | Ansible |
| Secrets Management | Vault |
| Secret Synchronization | External Secrets Operator |
| Container Security | Trivy |
| SBOM Generation | CycloneDX |
| Networking | Kubernetes Network Policies |
| Monitoring | Prometheus, Grafana |
| Logging | Loki, Promtail |
| Package Management | Helm |
| Registry | GHCR |


