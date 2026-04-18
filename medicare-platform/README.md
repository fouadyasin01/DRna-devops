# MediCare+ Platform Infrastructure
> Production-style Kubernetes platform using Terraform with PR-based infrastructure workflow simulation.

## Overview

This repository defines the Kubernetes platform layer for MediCare+ using Terraform as the primary Infrastructure as Code (IaC) tool, with an additional implementation using native Kubernetes manifests for comparison.

The platform layer provides a secure and controlled foundation for deploying healthcare applications.

---

## Tech Stack

- **Cloud & Orchestration:** Kubernetes  
- **Infrastructure as Code:** Terraform  
- **Containerization:** Docker  
- **Access Control:** Kubernetes RBAC  
- **Networking & Security:** NetworkPolicy (default-deny)  
- **CI/CD Approach:** PR-based workflow with Terraform plan validation (simulated)

## Platform Components

The infrastructure includes:

- Namespaces for environment isolation  
- ResourceQuota to control CPU, memory, and pod usage  
- LimitRange to enforce default and maximum container limits  
- NetworkPolicy to restrict pod-to-pod communication (default deny)  
- RBAC for least-privilege access control  

These components ensure security, stability, and compliance in a healthcare environment.

---

## Repository Structure
```
├── terraform/                 # Infrastructure as Code (source of truth)
│   ├── root/                  # Centralized Terraform configuration (main, providers, variables, outputs)
│   ├── environments/          # Environment-specific configuration (dev, staging, prod)
│   │   ├── dev/
│   │   │   └── terraform.tfvars
│   │   ├── staging/
│   │   │   └── terraform.tfvars
│   │   └── prod/
│   │       └── terraform.tfvars
│   └── modules/               # Reusable Terraform modules (namespace, rbac, netpol)
│
├── platform-manifests-demo/   # Kubernetes manifests (comparison approach)
│
├── docker/terraform/          # Reproducible Terraform execution environment
│
├── scripts/                   # Helper scripts (plan/apply/destroy with env support)
│
├── docs/                      # Screenshots and documentation (workflow, PRs, outputs)

```
---

## Terraform Architecture

Terraform is used to declaratively provision and manage the Kubernetes platform infrastructure across multiple environments.

### Environments

- dev  
- staging  
- prod  

Each environment:
- Uses shared modules  
- Is configured via `terraform.tfvars`  
- Produces isolated Kubernetes resources 

### Usage

#### Plan
```bash
./scripts/plan.sh <environment>
```

#### Apply
```bash
./scripts/apply.sh <environment>
```

Example:
```bash
./scripts/plan.sh dev
./scripts/apply.sh dev
```

---


## Baseline Infrastructure State

Before running `terraform plan` and applying any changes, the platform was already provisioned using Terraform with the following resources.

This baseline state serves as the reference for:

- Terraform plan execution (Dockerized)  
- PR-based infrastructure changes  

![Baseline Resources](./docs/all-resources.jpeg)

This confirms:
- Namespace already exists  
- ResourceQuota and LimitRange are configured  
- Default-deny NetworkPolicy is applied  
- RBAC resources (ServiceAccount, Role, RoleBinding) are present  

---

## Terraform Plan (Dockerized Execution)

Terraform is executed inside a container to ensure a consistent and reproducible environment.


#### Build Image
```bash
docker build \
  --build-arg UID=$(id -u) \
  --build-arg GID=$(id -g) \
  -t terraform-workspace docker/terraform
```

#### Run Plan
```bash
docker run --rm \
  -v $(pwd)/terraform:/workspace \
  -v ~/.kube:/home/terraform/.kube \
  terraform-workspace \
  -chdir=environments/dev plan
```

---

### Plan Output (Raw)

The following screenshots show the **actual Terraform output** (including state refresh and logs), not a filtered version:

![Plan Part 1](./docs/dockerplan1.jpeg)
![Plan Part 2](./docs/dockerplan2.jpeg)

---

### Key Changes

- ResourceQuota: pods **10 → 15**  
- RBAC: added **deployments (get)**  
- Summary:
```
Plan: 0 to add, 2 to change, 0 to destroy.
```

---

### Notes

- Raw output is kept to reflect real execution  
- For PRs/CI simulation, a clean summary is generated via:
```bash
./scripts/plan.sh dev
```
which produces:
```
plan-summary-dev.txt
```




## Workflow — PR-Based Infrastructure Changes (CI Simulation)

### Step 0 — Baseline State

- Pods limit: **10**
- RBAC: access to **pods only**

![Before](./docs/before.jpeg)
---

### Step 1 — Feature Branch & Changes

- Created branch:
  ```
  git checkout -b feat/update-dev-quota-and-rbac
  ```
- Updated `terraform.tfvars`:
  - pods: **10 → 15**
  - added RBAC rule for **deployments (workloads)**
- Pushed changes:
  ```
  git push origin feat/update-dev-quota-and-rbac
  ```

![Branch](./docs/branch.png)
---

### Step 2 — Pull Request + Plan (CI Simulation)

After pushing the feature branch, a Pull Request was opened to introduce the changes.

In a real CI/CD pipeline, opening a PR would automatically trigger a validation workflow (e.g., running `terraform plan`).  
In this project, this behavior is simulated manually by generating the plan and attaching it to the PR.

---

### Plan Generation

```bash
./scripts/plan.sh dev
```

This command generates a PR-friendly summary file:

```bash
plan-summary-dev.txt
```

---

### Pull Request Integration

- The content of `plan-summary-dev.txt` is copied directly into the PR description  
- This represents the **exact Terraform execution plan**, without state refresh and logs  
- No manual edits are made to the output   

---

![PR](./docs/pr-1.jpeg)
![PR](./docs/pr-2.jpeg)

![PR Files](./docs/pr-files.jpeg)


### What the Plan Shows

- ResourceQuota updated: **pods 10 → 15**  
- RBAC extended: **deployments read access added**  

---

### Why This Matters

- Simulates CI validation on PR creation  
- Provides visibility into infrastructure changes before merge  
- Ensures safe and reviewable updates  

---

---

### Step 3 — Apply & Verify (Post-Merge)

After the Pull Request was reviewed and merged, the infrastructure changes were applied.

In a real CI/CD pipeline, merging the PR would automatically trigger the apply stage.  
In this project, the apply step is executed manually to simulate that behavior:

```bash
./scripts/apply.sh dev
```

---

#### Verification

The cluster state was validated after applying the changes:

- Pods limit: **15**
- RBAC:
  - pods (get)
  - deployments (get)

![After](./docs/after.jpeg)
---


#### Key Takeaways

- Feature branch workflow for infra changes
- Dynamic Terraform plan (`plan-summary-dev.txt`)
- PR contains real infra diff
- CI/CD simulation for IaC validation
- Final state matches Terraform (no drift)


## Kubernetes Manifests (Comparison)

The platform-manifests-demo directory contains equivalent Kubernetes resources applied using kubectl.

kubectl apply -f platform-manifests-demo/

This demonstrates how the same infrastructure can be managed without Terraform.

---

## Terraform vs kubectl

kubectl:
- Simple and fast for manual operations
- No state or change tracking
- Prone to configuration drift

Terraform:
- Declarative Infrastructure as Code
- State management and drift detection
- Safer and more consistent at scale
- Suitable for regulated environments

---

## Security and Compliance

This platform enforces:

- Default-deny NetworkPolicy for traffic isolation
- Least-privilege RBAC for access control
- Resource quotas to prevent resource exhaustion

These controls support compliance requirements such as HIPAA.

---

## Key Design Principles

- Infrastructure as Code using Terraform
- Reusable modules across environments
- Environment-specific configuration via variables
- Separation of platform and application layers
- Reproducible infrastructure using Docker

---

## Summary

This project demonstrates:

- Multi-environment Terraform architecture
- Kubernetes platform engineering best practices
- Secure and compliant infrastructure design
- Comparison between kubectl and Terraform approaches

Terraform is the recommended method for managing platform infrastructure.
