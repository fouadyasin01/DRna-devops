# Ansible CrashLoopBackOff Remediation

This playbook implements automated remediation for Kubernetes CrashLoopBackOff incidents.

## Features

- Namespace safety validation
- Dry-run support using Ansible check mode
- Simulated rollout restart remediation
- Operational guardrails

## Run syntax validation

```bash
ansible-playbook \
-i inventory.ini \
podcrash-remediation.yml \
--syntax-check
