# OpenEMR Platform Automation & Observability (Ansible)

## Overview

This project showcases a production-grade DevOps implementation centered around Ansible as the primary automation engine.

It delivers two complementary capabilities:

### 1. Platform Automation & Observability
- End-to-end infrastructure provisioning
- Application deployment (OpenEMR)
- Monitoring and alerting system
- Failure simulation and validation

### 2. Incident Remediation & Configuration Drift Management
- Real-world incident resolution implemented as code
- Automated correction of misconfigurations
- Enforcement of security and system consistency

The system reflects real-world engineering practices by emphasizing idempotency, modular architecture, environment consistency, and observability-driven operations.

------------------------------------------------------------------------

## Architecture

The platform follows a layered architecture that separates orchestration, execution, observability, and validation. Ansible manages the control plane, while systemd ensures reliable and consistent runtime behavior.

---

### Control Plane (Ansible Automation)

The system is fully orchestrated using Ansible, providing a declarative and idempotent control layer for provisioning, configuration, and operational workflows.

**Playbooks**
- `site.yml` — end-to-end platform deployment (infrastructure and application)
- `deploy_monitoring.yml` — monitoring and alerting setup
- `teardown_monitoring.yml` — controlled removal of monitoring components
- `simulate_openemr_failure.yml` — failure injection for observability validation
- `fix_w01_issues.yml` — automated incident remediation and drift correction

**Roles**
- `common` — system hardening (SSH, firewall, user management)
- `docker` — container runtime installation and configuration
- `mysql` — database provisioning and lifecycle management
- `openemr` — application deployment and service exposure
- `health_check` — monitoring system (health checks, scheduling, alerting)
- `config-drift-w01` — incident remediation and configuration enforcement

This layer ensures:

- **Idempotency** — safe re-execution without unintended changes  
- **Modularity** — clear separation of responsibilities  
- **Reproducibility** — consistent environments across deployments  
- **Operational Control** — full lifecycle management via code  

---

### Runtime Layer (Target Hosts)

This layer represents the execution environment where application and monitoring components run.

- **OpenEMR API**
  - Python-based service managed via systemd  
  - Exposes the `/health` endpoint for monitoring  

- **Data Layer**
  - MySQL database provisioned and managed independently  

- **Monitoring System**
  - `health-check.service` (oneshot execution)  
  - `health-check.timer` (scheduled execution)  
  - Python health check script (isolated virtual environment)  

---

### Observability Flow

health-check.timer → health-check.service → health check script → `/health` endpoint (served by openemr-api.service) → evaluation → alert

- Retry and timeout logic improve reliability  
- Alerts are triggered only on state transitions (OK → FAIL, FAIL → OK)  

---

### Validation Layer

The system includes built-in validation through controlled failure scenarios:

- Failure is simulated using Ansible  
- OpenEMR service is intentionally stopped  
- Monitoring detects the failure and triggers alerts  
- Recovery is validated by restoring the service  

------------------------------------------------------------------------


## Usage

### Deploy Full Platform
```
ansible-playbook playbooks/site.yml --vault-pass-file .vault_pass.txt
```

### Deploy Monitoring
```
ansible-playbook playbooks/deploy_monitoring.yml --vault-pass-file .vault_pass.txt
```

### Simulate Failure
```
ansible-playbook playbooks/simulate_openemr_failure.yml --vault-pass-file .vault_pass.txt
```

### Teardown Monitoring
```
ansible-playbook playbooks/teardown_monitoring.yml --vault-pass-file .vault_pass.txt
```

### Incident Remediation

```
ansible-playbook playbooks/fix_w01_issues.yml --vault-pass-file .vault_pass.txt
```

------------------------------------------------------------------------

## Validation: Idempotency and Observability

### Idempotent Deployment

Run the main playbook twice:
```
ansible-playbook playbooks/site.yml --vault-pass-file .vault_pass.txt
```
#### First Run (Changes Applied)

![First Run](docs/screenshots/idempotency_first_run.jpeg)

#### Second Run (No Changes)

![Second Run](docs/screenshots/idempotency_second_run.jpeg)

The second execution reports zero changes, demonstrating that the
infrastructure is idempotent and safe to reapply.

------------------------------------------------------------------------

### OpenEMR Service Running on All Nodes

The OpenEMR API service is successfully deployed and running on both nodes using Ansible.

![OpenEMR Service Running](docs/screenshots/openemr_service_running.jpeg)


------------------------------------------------------------------------

### Monitoring System Deployment and Validation

```
 ansible-playbook playbooks/deploy-monitoring.yml --vault-pass-file .vault_pass.txt
```

![Monitoring Active](docs/screenshots/monitoring_playbook.jpeg)

##### The monitoring system is successfully deployed. Both the `health-check.timer` (scheduler) and `health-check.service` (execution unit) are operating correctly.

![Monitoring Active](docs/screenshots/monitoring_active.jpeg)



------------------------------------------------------------------------

### Monitoring and Alert Validation

#### Failure Detection

```
ansible-playbook playbooks/simulate_openemr_failure.yml --vault-pass-file .vault_pass.txt
```

##### This playbook intentionally stops the `openemr-api` service, causing the `/health` endpoint to become unavailable.  
##### As a result, the monitoring system detects the failure and triggers the Failure Alert.


![Failure Simulation](docs/screenshots/failure_simulation.jpeg)


##### Failure Alert Triggered (Webhook Notification)


![Failure Alert](docs/screenshots/alert_failure.png)


------------------------------------------------------------------------

#### Recovery Detection

##### After re-running the platform deployment:

```
ansible-playbook playbooks/site.yml --vault-pass-file .vault_pass.txt
```

##### the Opememr service is Started and Enabled Again

![Start and Enable opememr service Again ](docs/screenshots/rerun-site-play.jpeg)

##### Recovery Alert Triggered (State Transition: FAIL → OK)

![Recovery Alert](docs/screenshots/alert_recovery.png)


The alerting system is state-aware, ensuring alerts are triggered only
on status transitions.

------------------------------------------------------------------------

## Incident Response & Automation (Real Case Study)

As part of this project, a real production-like incident was reproduced and resolved using Ansible.

###  Incident

Patient portal outage caused by database connectivity failure.

---

###  Root Cause

- Incorrect database hostname in `/etc/medicare/config.php`  
- Configuration drift between expected and actual system state  
- Absence of centralized configuration management  

---

###  Automated Remediation

The issue was addressed using Ansible by implementing a dedicated role:

- **Role:** `config-drift-w01`  
- **Playbook:** `fix_w01_issues.yml`  

#### Fixes Applied

- Corrected database hostname  
- Enforced secure file permissions  
- Applied SSH hardening (disabled root login & password authentication)  
- Ensured firewall configuration (UFW)  

---

###  Validation

- **First run:** configuration corrected (`changed`)  
- **Second run:** no changes (`ok`) confirming idempotency  

 Detailed prediction and validation:  
`docs/PREDICTION-W01.md`

---

###  Outcome

- Configuration drift eliminated  
- System state standardized and reproducible  
- Incident resolution fully automated and reusable  

##### This demonstrates how infrastructure issues can be systematically prevented and resolved using Infrastructure as Code.
------------------------------------------------------------------------


## Secrets Management

Sensitive data such as database credentials and webhook URLs are securely managed using Ansible Vault:

```
ansible-vault edit group_vars/all/secrets.yml
```

------------------------------------------------------------------------

## Key Concepts Demonstrated

-   Infrastructure as Code (Ansible)
-   Idempotency
-   systemd orchestration
-   Monitoring and observability
-   Failure simulation
-   Secure configuration

------------------------------------------------------------------------

## Production Considerations

-   Centralized monitoring (Prometheus, Alertmanager)
-   Centralized logging (ELK, Loki)
-   High availability
-   CI/CD pipelines
-   Secret management systems

------------------------------------------------------------------------

## Conclusion

Provision → Configure → Deploy → Monitor → Simulate Failure → Validate

This project demonstrates the ability to design, automate, observe, and validate a complete system in a production-like environment using modern DevOps practices.
