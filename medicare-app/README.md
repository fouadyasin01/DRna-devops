# Medicare App

## Overview
This project is part of an end-to-end GitOps implementation. It contains the application code for a microservices-based system integrated with a CI/CD pipeline and GitOps workflow using Kubernetes, ArgoCD, Argo Rollouts, and GitHub Actions.

---

## Architecture

The project is organized with a clear separation between application code and deployment configuration:

- `medicare-app/` contains the application source code for all microservices
- `medicare-gitops/` contains the Kubernetes manifests and Kustomize overlays used for deployment

A centralized CI pipeline connects both layers by building container images from the application code and updating the corresponding deployment manifests.

---

## CI Pipeline

The CI pipeline is implemented using GitHub Actions and defined in:

`.github/workflows/ci-gitops.yaml`

It is designed to support selective builds and deployments based on changes at the microservice level.

### Behavior

- The pipeline is triggered when changes occur inside `medicare-app/` or manually when needed
- It detects which microservice has been modified using path-based filtering
- Only the affected service is:
  - tested
  - built
  - pushed as a Docker image to GitHub Container Registry (GHCR)
  - updated in the corresponding Kustomize overlay under `medicare-gitops/apps/*/overlays/dev`

This ensures that application changes are automatically propagated to the GitOps configuration, allowing ArgoCD to synchronize the cluster and Argo Rollouts to apply the appropriate deployment strategy.

---

## Automated Microservice Builds

- Each microservice is built independently
- Changes are detected per service directory
- Only modified services trigger build and deployment
- Image tags are versioned using the commit SHA

This enables efficient and scalable microservice delivery.

---

## Deployment Strategies

### Blue-Green Deployment (medicare-portal)

- Two environments: stable and preview
- New versions are deployed to the preview environment
- Traffic is switched after validation

### Canary Deployment (messaging-service)

- Traffic is gradually shifted to the new version
- Rollout is performed in controlled steps

---

## Testing

Both services include health check tests using pytest.

Run tests:

```bash
pytest
```

---

## Key Concepts Demonstrated

- Microservices architecture
- Selective CI execution based on file changes
- Docker image build and registry integration (GHCR)
- GitOps workflow with automated manifest updates
- Progressive delivery using Argo Rollouts
- Kustomize-based configuration management

---

## Notes

- This project separates application code from deployment configuration
- All Kubernetes resources are managed through the GitOps layer
- The CI pipeline ensures synchronization between code changes and cluster state
