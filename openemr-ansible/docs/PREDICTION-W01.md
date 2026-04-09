# Task 4 Prediction (Before First Run)

## Context

The system is assumed to be in a broken and non-compliant state based on the Week 01 incident:

- Incorrect database hostname in configuration file
- Weak SSH security configuration (root login enabled, password authentication allowed)
- Missing or disabled firewall rules
- Incorrect file and directory permissions

These issues caused the application outage and represent configuration drift from the desired system state.

---

## Expected Results

| Task | Expected Result |
|------|---------------|
| Fix DB host configuration | changed |
| Set config file permissions | changed |
| Set log directory permissions | changed |
| Disable root login | changed |
| Disable password authentication | changed |
| Install UFW | changed |
| Allow SSH through firewall | changed |
| Enable UFW | changed |

---

## Explanation

All tasks are expected to return **"changed"** on the first run because the system is not aligned with the desired configuration state.

The playbook is designed to enforce a declarative configuration, meaning it will automatically correct any deviations (configuration drift) from the expected setup.

---

## Idempotency Expectation

On subsequent executions of the playbook:

- All tasks should return **"ok"**
- No changes should be applied
- The system remains stable and compliant

This demonstrates that the playbook is **idempotent** and safely repeatable.

---

## Key Concept: Configuration Drift

The root cause of the incident was configuration drift — the system configuration diverged from the intended state.

This playbook ensures:

- Continuous enforcement of the correct configuration
- Automatic correction of manual misconfigurations
- Prevention of future outages caused by drift
