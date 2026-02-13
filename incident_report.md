# Incident Report -- MediCare+ Patient Portal Outage

## Incident Overview

-   **Time Detected:** 03:14 AM
-   **Severity:** Critical
-   **Impact:** Patient Portal DOWN -- Nurses unable to access patient
    records
-   **Reported By:** Monitoring System
-   **Incident Responder:** Fouad Yasin
-   **Team:** DevOps

------------------------------------------------------------------------

## Timeline

-   **03:14 AM** -- Alert triggered: Patient Portal unavailable.
-   **03:16 AM** -- Verified service status
    (`systemctl status medicare.service`) -- service running.
-   **03:18 AM** -- Checked service logs (`journalctl -u medicare`) --
    no system-level errors.
-   **03:20 AM** -- Tested application endpoint -- app responding on
    port 8080.
-   **03:21 AM** -- Health endpoint returned HTTP 503 (unhealthy).
-   **03:23 AM** -- Verified MySQL service on db-server -- running
    normally.
-   **03:25 AM** -- Confirmed network connectivity (ping + nc to
    port 3306) -- successful.
-   **03:27 AM** -- Reviewed application logs -- error: "Cannot connect
    to SQL server on wrong-hostname.internal"
-   **03:29 AM** -- Inspected /etc/medicare/config.php -- incorrect DB
    hostname found.
-   **03:31 AM** -- Updated configuration with correct hostname.
-   **03:32 AM** -- Restarted service.
-   **03:34 AM** -- Health check returned 200 OK.
-   **03:35 AM** -- Portal functionality restored.

------------------------------------------------------------------------

## Root Causes

### Root Cause 1 -- Incorrect Database Hostname

An invalid database hostname (`wrong-hostname.internal`) was configured
in `/etc/medicare/config.php`, preventing database connectivity and
causing application health checks to fail.

### Root Cause 2 -- Weak Configuration & Permission Model

-   Application relied on a static configuration file instead of
    environment-based configuration.
-   Sensitive credentials were stored directly in a config file.
-   File permissions were inconsistent and required correction (config
    file updated to 640; log directory updated to 755).

### Root Cause 3 -- Lack of Centralized Logging

Application logs were written to local files while systemd logs were
separate in journald. This fragmented observability and slowed diagnosis
during the incident.

------------------------------------------------------------------------

## Resolution Steps

1.  Identified database connection error in application logs.
2.  Corrected DB hostname in `/etc/medicare/config.php`.
3.  Restarted medicare service to apply changes.
4.  Validated database connectivity and application health endpoint.
5.  Standardized logging configuration via journald.
6.  Corrected file and directory permissions to align with best
    practices.

------------------------------------------------------------------------

## Prevention Recommendations

1.  **Configuration Validation**
    -   Implement startup validation to fail fast if DB connectivity
        fails.
2.  **Environment-Based Configuration**
    -   Transition database configuration to environment variables or a
        secrets management solution.
    -   Avoid hardcoded credentials in static files.
3.  **Centralized Logging**
    -   Standardize logging through journald or a centralized log
        aggregation system.
    -   Ensure logs are searchable and monitored.
4.  **Improved Monitoring**
    -   Add proactive alerts for DB connection failures.
    -   Separate liveness and readiness checks.
5.  **Least Privilege Model**
    -   Run service under a dedicated system user.
    -   Apply minimal required permissions for configuration and logs.
6.  **Architectural Improvements (System-Level Resilience)**
    - Move toward a microservices-based architecture to decouple components and isolate failures.
    - Avoid Single Points of Failure (SPOFs) by introducing redundancy for critical services such as the database
    - Design the system so that configuration mistakes do not bring down the entire platform.
    - Treat incidents as systemic weaknesses rather than human errors.
    
------------------------------------------------------------------------

## Conclusion

The outage was triggered by a configuration error but exposed weaknesses
in configuration validation, logging architecture, and operational
safeguards. Corrective and preventive measures have been implemented to
reduce recurrence risk and improve system resilience.
