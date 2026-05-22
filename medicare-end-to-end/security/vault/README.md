# Vault and External Secrets Operator Integration

## Overview

This implementation integrates HashiCorp Vault with Kubernetes using External Secrets Operator (ESO) to centralize and secure secret management for the Medicare+ platform.

Architecture:

Vault → External Secrets Operator → Kubernetes Secrets → Applications

## Components

- HashiCorp Vault deployed in Kubernetes
- Kubernetes authentication enabled
- External Secrets Operator (ESO)
- ClusterSecretStore for centralized Vault access
- ExternalSecret resources per environment

## Secrets Migrated

The following secrets were migrated from hardcoded Kubernetes Secret manifests into Vault:

- medicare-secret (dev/staging/prod)
- slack-webhook

Vault paths:

- secret/medicare/dev/mysql
- secret/medicare/staging/mysql
- secret/medicare/prod/mysql
- secret/monitoring/slack

## Why ESO Was Used

ESO allows Kubernetes Secrets to be dynamically synchronized from Vault while preserving existing secret names already referenced by deployments and Helm charts.

This minimizes application refactoring and integrates cleanly with GitOps workflows.

## Why GHCR Secrets Remained Kubernetes Secrets

GHCR image pull secrets remain Kubernetes Secrets because kubelet requires registry credentials before pod startup. Vault injection occurs after pod creation, making imagePullSecrets unsuitable for Vault synchronization.

## Security Improvements

- No plaintext application secrets stored in Git
- Centralized secret management with Vault
- Kubernetes authentication with ServiceAccount identity
- Least-privilege Vault policies
- Automatic secret reconciliation through ESO
- Vault audit logging enabled for compliance visibility

## Validation

ExternalSecrets were validated using:

kubectl get externalsecret -A

Generated Kubernetes Secrets were verified after deleting manually-created secrets to confirm Vault became the source of truth.
