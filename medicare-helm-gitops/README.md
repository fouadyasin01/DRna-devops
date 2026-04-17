# Medicare GitOps Helm
## Multi-Environment Kubernetes Deployment with Helm and ArgoCD ApplicationSet

This project demonstrates a production-grade GitOps platform focused on Helm-based application packaging and scalable multi-environment deployments using ArgoCD ApplicationSet.

A single Gateway exposes multiple environments, enabling instant access to different application versions through path-based routing.

/dev/*      → Development environment  
/staging/*  → Staging environment  
/prod/*     → Production environment  

This design allows consistent infrastructure while maintaining strict separation between environments and application versions.

---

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


### Environment Awareness

Each application uses its corresponding Helm values file (values-dev.yaml, etc.), enabling reusable templates with environment-specific configuration.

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

This project demonstrates how Helm and ArgoCD ApplicationSet can be used to build a scalable multi-environment Kubernetes platform where a single gateway enables controlled access to multiple application versions, while maintaining a clean separation between infrastructure provisioning and application delivery.
