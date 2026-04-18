# Config Drift Remediation Role

## Description

The `config-drift` role automates the remediation of system misconfigurations identified during the Week 01 incident. It enforces a secure and consistent system state by correcting configuration drift and applying best practices.

This role transforms manual incident fixes into repeatable, idempotent infrastructure as code.

---

## Incident Context

During the Week 01 outage, the application failed due to multiple configuration issues:

- Incorrect database hostname in `/etc/medicare/config.php`
- Weak SSH security configuration
- Missing or improperly configured firewall rules
- Inconsistent file permissions

This role addresses all of these issues declaratively.

---

## Responsibilities

- Fix incorrect database hostname (configuration drift)
- Enforce secure file permissions on configuration files
- Ensure correct permissions for log directories
- Harden SSH configuration:
  - Disable root login
  - Disable password authentication
- Install and configure UFW firewall
- Allow SSH access and enforce firewall rules

---

## Variables

| Variable | Description | Example |
|----------|------------|--------|
| medicare_db_host | Correct database hostname | db-server |

---

## Idempotency

This role is fully idempotent:

- First run → applies required changes (`changed`)
- Subsequent runs → no changes (`ok`)

This ensures safe and repeatable execution.

---

## Configuration Drift Management

The role enforces a desired system state. Any manual misconfiguration (e.g., incorrect database hostname) is automatically corrected on the next run.

This prevents recurrence of incidents caused by configuration drift.

---

## Execution Context

This role was executed in local mode (`hosts: localhost`) to simulate the original Week 01 environment, where only a single server was available.

---

## Mapping to Incident

| Incident Issue | Remediation Task |
|--------------|----------------|
| Wrong DB hostname | `lineinfile` task |
| Weak SSH security | SSH hardening tasks |
| Missing firewall | UFW configuration tasks |
| Incorrect permissions | File module tasks |

---

## Notes

- Uses Ansible modules: `lineinfile`, `file`, `ufw`, `apt`
- Follows least privilege and security best practices
- Designed for Linux-based systems (Ubuntu)

