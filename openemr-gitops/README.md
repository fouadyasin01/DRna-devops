# OpenEMR GitOps Deployment with ArgoCD

## Overview

This project demonstrates a GitOps-based deployment workflow using
ArgoCD to manage a healthcare application on Kubernetes. The deployment
follows a declarative model where the desired state is defined in Git,
and ArgoCD continuously ensures that the cluster reflects that state.

## Repository Structure

```text
openemr-gitops/
├── apps/
│   └── medicare/
│       ├── deployment.yaml
│       ├── service.yaml
│       ├── configmap.yaml
│       └── kustomization.yaml
│
└── argocd/
    └── medicare-app.yaml

```

## ArgoCD Setup

ArgoCD was installed in the argocd namespace and configured as the
deployment controller for this project.

Configuration steps included: - Installing ArgoCD components in the
cluster - Authenticating using the ArgoCD CLI - Changing the default
admin password - Connecting the Git repository as the source of
application manifests

## Application Deployment

An ArgoCD Application was defined to deploy the OpenEMR workload using
Kubernetes manifests stored in Git.

Configuration details: - Repository: GitHub - Branch: week-05 - Path:
openemr-gitops/apps/medicare - Namespace: medicare

All resources are deployed exclusively through ArgoCD. No direct kubectl
apply operations are used.

## GitOps Workflow

1.  Changes are committed and pushed to the Git repository\
2.  ArgoCD detects updates in the configured branch\
3.  ArgoCD compares the desired state with the live cluster state\
4.  Differences are reconciled automatically

This ensures that Git remains the single source of truth for
deployments.

## Automated Synchronization

syncPolicy: automated: prune: true selfHeal: true

This configuration enables: - Automatic deployment on every commit\
- Removal of obsolete resources\
- Correction of configuration drift

## Health Checks

The deployment includes readiness and liveness probes.

These probes allow ArgoCD to evaluate application health and report
accurate status in the UI and CLI.

## Rollback Procedure

ArgoCD supports rollback to previous application revisions using both
CLI and UI.

CLI Example:

argocd app history medicare argocd app rollback medicare
`<REVISION_ID>`{=html}

This operation restores the application to a previously known stable
state.

### Important Note on Auto-Sync

When automated synchronization is enabled, rollback via ArgoCD is
temporary unless the change is also reflected in Git.

After a rollback: - ArgoCD may detect a difference between the cluster
state and the Git repository\
- Auto-sync will re-apply the state defined in Git

### Recommended GitOps Approach

git revert `<bad-commit>`{=html} git push

This ensures: - Git remains the single source of truth\
- ArgoCD applies the correct version automatically\
- The rollback is consistent and durable

## Failure Scenario

A failure scenario was tested by introducing an invalid container image.

Outcome: - ArgoCD detected the issue and marked the application as
degraded\
- Health checks reflected the failure\
- Rollback successfully restored the application

## GitOps Benefits in Healthcare

Using GitOps in healthcare environments provides:

-   Full auditability of deployment changes\
-   Traceability through version-controlled history\
-   Reduced risk from manual operations\
-   Faster recovery through rollback mechanisms

## Conclusion

This project demonstrates how ArgoCD enables automated, consistent, and
reliable deployments using GitOps principles. By enforcing Git as the
source of truth and eliminating manual intervention, the system achieves
improved operational stability and deployment safety.

