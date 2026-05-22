# Security Hardening Prediction

## First Run on Fresh VM

| Task | Expected Result |
|---|---|
| Update apt cache | changed |
| Install security packages | changed |
| Ensure devops user exists | changed |
| Disable SSH root login | changed |
| Disable SSH password authentication | changed |
| Configure SSH listening port | ok |
| Enforce minimum password length | changed |
| Allow SSH through firewall | changed |
| Enable UFW firewall | changed |

## Second Run on Already Hardened VM

| Task | Expected Result |
|---|---|
| Update apt cache | ok |
| Install security packages | ok |
| Ensure devops user exists | ok |
| Disable SSH root login | ok |
| Disable SSH password authentication | ok |
| Configure SSH listening port | ok |
| Enforce minimum password length | ok |
| Allow SSH through firewall | ok |
| Enable UFW firewall | ok |

## Relationship with Kubernetes Pod Security Standards

This Ansible playbook applies the same hardening principles implemented with Kubernetes Pod Security Standards (PSS):

- least privilege
- secure defaults
- restricted access
- immutable configuration
- defense in depth

Ansible hardens the Linux VM infrastructure while Kubernetes PSS hardens containerized workloads running on the cluster.
