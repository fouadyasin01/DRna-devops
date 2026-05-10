# Medicare GitOps Helm
> A Helm-based GitOps platform enabling multi-environment Kubernetes deployments through a single entry point using path-based routing and ArgoCD ApplicationSet

## Multi-Environment Kubernetes Deployment with Helm and ArgoCD ApplicationSet

This project demonstrates a production-grade GitOps platform focused on Helm-based application packaging and scalable multi-environment deployments using ArgoCD ApplicationSet.

A single Gateway exposes multiple environments, enabling instant access to different application versions through path-based routing.

/dev/*      → Development environment  
/staging/*  → Staging environment  
/prod/*     → Production environment  

This design allows consistent infrastructure while maintaining strict separation between environments and application versions.

---

## Problem & Approach

Managing multiple environments in Kubernetes often leads to duplicated infrastructure, inconsistent configurations, and complex exposure of services.

This project solves these challenges by:

- Using a **single Gateway** to expose all environments  
- Leveraging **path-based routing** to isolate environments (/dev, /staging, /prod)  
- Structuring applications as **independent Helm charts** with environment-specific values  
- Automating deployments using **ArgoCD ApplicationSet**  

This results in a scalable, consistent, and production-aligned GitOps workflow.

## Architecture Overview

The platform is structured into three core layers:

Terraform → Infrastructure provisioning  
Helm → Application packaging and configuration  
ArgoCD ApplicationSet → Multi-environment deployment orchestration  

Request flow:

Client → Gateway → HTTPRoute → Namespace → Service → Application  

---

## Gateway and Routing Design

The platform uses a single shared Gateway with multiple HTTPRoutes (one per environment).

- **One Gateway**  
  Acts as the unified entry point to the cluster, reducing infrastructure complexity and avoiding duplication of load balancers.

- **Multiple HTTPRoutes (per environment)**  
  Each environment (dev, staging, prod) defines its own routing rules, ensuring isolation while sharing the same external access layer.

This design enables:

- Path-based routing (/dev, /staging, /prod)  
- Clear separation between environments  
- Centralized traffic management  
- Simplified exposure of services  

In practice, this means all environments are accessible through a single endpoint, while remaining logically isolated inside the cluster.

---

## Core Capability: Path-Based Multi-Environment Access

All environments are accessible through a single entry point using Kubernetes Gateway API.

| Path Prefix   | Namespace           | Purpose                |
|--------------|--------------------|------------------------|
| /dev         | medicare-dev       | Development            |
| /staging     | medicare-staging   | Pre-production testing |
| /prod        | medicare-prod      | Production             |

This enables:

- Immediate switching between environments  
- Direct comparison of application versions  
- Simplified routing and reduced infrastructure overhead  

## Live Routing Preview

All environments are accessible through a single entry point using path-based routing.  
Each request is routed to its corresponding environment and returns the expected application response.

### Development (/dev)

![dev portal](https://github.com/user-attachments/assets/7c2b0850-9df3-4b4a-b898-20cf9129f982)

![dev messaging](https://github.com/user-attachments/assets/a1c394ca-c184-4b6a-9281-7cf4971167d6)

### Staging (/staging)

![staging portal](https://github.com/user-attachments/assets/09ebaf59-0c5d-441e-bfeb-70e688cb63e3)

![staging messaging](https://github.com/user-attachments/assets/b12a80cd-de2d-4fad-89ed-e51415ac1d8c)

### Production (/prod)

![prod portal](https://github.com/user-attachments/assets/0dd2d5d1-9aa6-48f8-a376-776d809f097b)

![prod messaging](https://github.com/user-attachments/assets/53e37d44-2789-43e5-a584-48dc1cde706a)

---

## Helm: Application Packaging Layer

Helm is the central abstraction for defining and managing applications in this platform.

Each component is packaged as an independent chart:

- medicare-portal  
- medicare-messaging  
- mysql (stateful with replication)  
- httproutes (Gateway API routing)  

### Environment-Specific Configuration

Each chart supports multiple environments through dedicated values files:

values-dev.yaml  
values-staging.yaml  
values-prod.yaml  

This approach provides:

- Reusable templates across environments  
- Clear separation between configuration and logic  
- Consistent and repeatable deployments  

---

## ArgoCD ApplicationSet: Deployment Orchestration

This ApplicationSet uses a matrix generator to dynamically create applications across environments and services.

It combines:
- **Environments** (dev, staging, prod) → namespace + values file  
- **Applications** (mysql, messaging, portal, httproutes)  

This automatically generates all app × environment deployments without duplication.

## ArgoCD Applications Overview

All applications across environments are dynamically generated and managed using ApplicationSet.

- 12 applications (4 services × 3 environments)  
- All applications are **Synced** and **Healthy**

![argocd apps 1](https://github.com/user-attachments/assets/925d0f12-0ac3-4acf-a041-4570b8a75e43)

![argocd apps 2](https://github.com/user-attachments/assets/d99ece71-7ac8-4ab8-a297-db648307e9e9)


### Environment Awareness

Each application uses its corresponding Helm values file (values-dev.yaml, etc.), enabling reusable templates with environment-specific configuration.

---

### Key Capabilities

- Automated sync (self-heal + prune)  
- Environment-aware deployments  
- Ordered rollout using sync waves:
  mysql → messaging → portal → httproutes  
- Automatic namespace creation  

This ensures scalable and consistent deployments without duplication.

---

## Infrastructure Layer (Terraform)

Terraform provisions foundational infrastructure components:

- Namespaces per environment  
- RBAC configuration  
- NetworkPolicies enforced in production (medicare-prod)  
- Shared Gateway (single entry point)  
- Resource requests and limits (for workload reliability and scheduling)  
- Runtime data extraction (NodePort)  

---
## Deployment Overview

This project is designed to run in a Kubernetes environment with pre-installed components and secure configuration.

### Requirements

- Kubernetes cluster (k3s, kind, or managed)
- ArgoCD installed and configured
- NGINX Gateway Controller installed
- Access to private container registry (GHCR)
- Environment-specific secrets configured (database credentials, registry tokens)

---

### Deployment Flow

1. **Provision infrastructure (Terraform)**  
   Creates namespaces, RBAC, Gateway, and NetworkPolicies per environment.

2. **Apply ArgoCD ApplicationSet**  
   Dynamically generates and deploys applications across environments using Helm.

3. **Access applications via Gateway**  
   Each environment is exposed through path-based routing:

   - /dev/portal  
   - /staging/portal  
   - /prod/portal  

---

### Notes

- This setup assumes pre-configured secrets for each environment  
- Container images are stored in a private registry (GHCR)  
- The platform is intended to reflect a production-like GitOps workflow rather than a local quick-start setup  


## Repository Structure
```
terraform/          # infrastructure as code layer (provisions namespaces, RBAC, Gateway)
  modules/          # reusable Terraform components (namespace, rbac, gateway, etc.)
  environments/     # environment-specific configs (dev, staging, prod) with isolated state
  root/             # Terraform entry point (wires modules and exposes outputs like NodePort)

helm/               # application packaging layer using Helm charts
  medicare-portal/      # frontend service chart (uses env-specific values files)
  medicare-messaging/   # messaging backend chart (configurable per environment)
  mysql/                # database chart with replication and initialization scripts
  httproutes/           # Gateway API routing rules (path-based env routing: /dev, /staging, /prod)

argocd/            # GitOps delivery layer
  applicationset.yaml   # dynamically generates apps across environments and services (matrix strategy)
                        # applies sync waves for ordered deployment (mysql → messaging → portal → routing)
                        # injects environment-specific Helm values (values-dev.yaml, etc.)
```
---

## Key Highlights

- Helm-based modular application architecture  
- ApplicationSet-driven multi-environment deployments  
- Path-based routing using Kubernetes Gateway API  
- Single entry point for all environments  
- Clear separation between infrastructure, configuration, and delivery  
- Scalable GitOps design  

---

## What This Project Demonstrates

- Helm-centric application design  
- Scalable multi-environment deployments using ApplicationSet  
- GitOps workflows with ArgoCD  
- Separation of concerns between infrastructure and applications  
- Integration of infrastructure outputs into application configuration  

---

## Future Improvements

- CI/CD pipeline for automated Terraform to Helm integration  
- Remote Terraform backend (S3 or GCS)  
- Observability stack (Prometheus and Grafana)  
- TLS and external DNS integration  

---

## Summary

This project demonstrates a production-oriented GitOps platform where:

- Helm enables modular and reusable application design  
- ArgoCD ApplicationSet ensures scalable multi-environment deployments  
- A single Gateway provides unified access to multiple environments  
- Path-based routing enables instant switching between application versions  

The result is a clean, scalable, and extensible Kubernetes platform aligned with real-world DevOps practices.
