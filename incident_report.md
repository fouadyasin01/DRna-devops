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
