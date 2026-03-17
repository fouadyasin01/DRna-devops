# Medicare GitOps

## Overview

This project is part of an end-to-end GitOps implementation.

It contains the Kubernetes manifests and configuration required to deploy a microservices-based system using a fully automated workflow powered by:

- GitHub Actions (CI)
- ArgoCD (Continuous Delivery)
- Argo Rollouts (Progressive Delivery)
- Kustomize (Configuration Management)

The system follows a declarative model where Git serves as the single source of truth for the cluster state.

---

## Architecture

The project is organized with a clear separation of concerns:

- `medicare-app/`  
  Contains application source code for all microservices

- `medicare-gitops/`  
  Contains Kubernetes manifests and deployment configuration

A CI pipeline builds container images from `medicare-app/` and updates the GitOps manifests. ArgoCD continuously reconciles the cluster to match the desired state defined here.

---

## Repository Structure

```bash
medicare-gitops/
├── apps/
│   ├── db/
│   │   ├── base/                # Kubernetes manifests (StatefulSet, Services, ConfigMap)
│   │   └── overlays/dev/        # Environment-specific configuration
│   │
│   ├── gateway/
│   │   ├── base/                # Gateway + HTTPRoute manifests
│   │   └── overlays/dev/
│   │
│   ├── messaging/
│   │   ├── base/                # Rollout (Canary), Service, ConfigMap
│   │   └── overlays/dev/
│   │
│   └── portal/
│       ├── base/                # Rollout (Blue-Green), Services, ConfigMap
│       └── overlays/dev/
│
├── argocd/
│   └── applications/
│       └── dev/                 # ArgoCD child applications
│
├── infrastructure/              # Shared cluster resources (namespace, gatewayclass)
│
├── clusters/
│   └── dev/
│       └── bootstrap-dev.yaml   # Root ArgoCD application (App of Apps)
│
└── README.md
```

---

## Kubernetes Manifests

All Kubernetes manifests are defined under the `apps/*/base/` directories.

These include:

- StatefulSets (for database workloads)
- Services
- ConfigMaps
- Argo Rollouts resources (used instead of standard Deployments for application services)

The `overlays/dev/` directories reference these base manifests using Kustomize and apply environment-specific configuration.

ArgoCD deploys overlays, which compose the base manifests into the final desired state.

---

## Kustomize and Environment Scalability

This repository uses a base and overlays structure:

- `base/` → reusable manifests
- `overlays/dev/` → environment-specific configuration

This design allows easy extension to new environments:

```
overlays/
├── dev/
├── staging/
└── prod/
```

---

## CI Integration

The CI pipeline is defined in:

`.github/workflows/ci-gitops.yaml`

It performs the following:

- Detects changes per microservice using path-based filtering
- Runs tests (pytest) only for the affected services
- Builds Docker images for the modified microservices
- Pushes images to GitHub Container Registry (GHCR)
- Updates image tags in the GitOps manifests using Kustomize
- Commits and pushes the updated manifests to this directory, which triggers ArgoCD synchronization

---

## GitOps Workflow

1. Changes in `medicare-app/` trigger the CI pipeline
2. The pipeline identifies affected services and validates them through tests
3. Docker images are built and pushed to GitHub Container Registry (GHCR)
4. GitOps manifests are updated using Kustomize
5. Changes are committed and pushed to this directory
6. ArgoCD detects the updates and synchronizes the cluster state
7. Argo Rollouts applies the deployment strategies (Canary and Blue-Green)

---

## ArgoCD – App of Apps Pattern

- Root application: `clusters/dev/bootstrap-dev.yaml`
- Child applications: `argocd/applications/dev/`

Each child app represents a system component:

- infrastructure
- db
- messaging
- portal
- gateway

---

## Sync Waves (Deployment Ordering)

| Component      | Sync Wave |
|----------------|----------|
| infrastructure | 0        |
| db             | 1        |
| portal         | 2        |
| messaging      | 2        |
| gateway        | 3        |

This ensures correct dependency ordering.

---

## Cluster Bootstrapping

The cluster is initialized using:

```bash
kubectl apply -f medicare-gitops/clusters/dev/bootstrap-dev.yaml
```

This creates the root ArgoCD application (App of Apps), which is responsible for deploying all child applications and infrastructure components.

This is the only manual step required. All subsequent changes are fully automated through the CI/CD and GitOps workflow:

- CI updates the manifests after application changes
- ArgoCD detects and synchronizes the cluster state
- Argo Rollouts applies the defined deployment strategies

The system continuously reconciles the cluster to match the desired state defined in Git.


## Progressive Delivery

- Blue-Green → portal  
- Canary → messaging  

Implemented using Argo Rollouts.

---

## Key Concepts

- GitOps (Git as source of truth)
- Kustomize (base + overlays)
- ArgoCD App of Apps
- Sync waves
- Argo Rollouts (Canary & Blue-Green)
- CI/CD integration

---

## Summary

This project demonstrates a complete GitOps workflow, from application changes to automated deployment, using modern cloud-native tools and best practices.