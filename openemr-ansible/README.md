# OpenEMR Platform Automation & Observability (Ansible)

## Overview

This project demonstrates a production-oriented DevOps implementation
centered around Ansible as the primary automation engine. It covers the
full lifecycle of infrastructure provisioning, configuration management,
application deployment, monitoring, alerting, and failure validation.

The system reflects real-world practices by emphasizing idempotency,
modular role-based architecture, environment separation, and
observability-driven operations.

------------------------------------------------------------------------


## Architecture

The platform follows a layered architecture that separates orchestration, execution, observability, and validation. Ansible manages the control plane, while systemd ensures reliable and consistent runtime behavior.

---

### Control Plane (Ansible Automation)

The system is fully orchestrated using Ansible, providing a declarative and idempotent control layer for provisioning, configuration, and operational workflows.

**Playbooks**
- `site.yml` — end-to-end platform deployment (infrastructure and application)
- `deploy_monitoring.yml` — provisioning of the monitoring and alerting system
- `teardown_monitoring.yml` — controlled removal of monitoring components
- `simulate_openemr_failure.yml` — intentional service disruption to validate observability and alerting

**Roles**
- `common` — baseline system configuration and hardening (SSH, firewall, user management)
- `docker` — container runtime installation and configuration
- `mysql` — database provisioning and service management
- `openemr` — application deployment, including API service exposure
- `health_check` — monitoring implementation (health checks, scheduling, alerting)

This layer provides:

- **Idempotency** — safe re-execution without unintended changes  
- **Modularity** — clear separation of responsibilities through roles  
- **Reproducibility** — consistent environments across deployments  
- **Operational Control** — ability to deploy, monitor, and simulate failures through code  

---

### Runtime Layer (Target Hosts)

This layer represents the execution environment where application and monitoring components run.

- **OpenEMR API**
  - Python-based service managed via systemd  
  - Exposes the `/health` endpoint for monitoring  

- **Data Layer**
  - MySQL database provisioned and managed independently  

- **Monitoring System**
  - `health-check.service` (oneshot execution unit)  
  - `health-check.timer` (scheduled execution)  
  - Python health check script running in an isolated virtual environment  

---

### Observability Flow

health-check.timer → health-check.service → health check script → `/health` endpoint (served by openemr-api.service) → evaluation → alert

- Retry and timeout logic improve reliability  
- Alerts are triggered only on state transitions (OK → FAIL, FAIL → OK)  

---

### Validation Layer

The system includes built-in validation through controlled failure scenarios:

- Failure is simulated using Ansible  
- The OpenEMR service is intentionally stopped  
- The monitoring system detects the failure and triggers alerts  
- Recovery is verified by restoring the service  


------------------------------------------------------------------------

## Usage

Deploy full platform:
```
ansible-playbook playbooks/site.yml --vault-pass-file .vault_pass.txt
```

Deploy monitoring:
```
ansible-playbook playbooks/deploy_monitoring.yml --vault-pass-file .vault_pass.txt
```

Simulate failure:
```
ansible-playbook playbooks/simulate_openemr_failure.yml --vault-pass-file .vault_pass.txt
```

Teardown monitoring:
```
ansible-playbook playbooks/teardown_monitoring.yml --vault-pass-file .vault_pass.txt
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
