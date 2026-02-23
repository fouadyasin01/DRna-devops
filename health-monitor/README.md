# Health Monitor

A production-style health monitoring system for OpenEMR environments,
built with Python and deployed using systemd.

This project implements HTTP and database monitoring, retry logic,
state-aware alerting, and automated execution via a systemd timer.

------------------------------------------------------------------------

## Architecture Overview

The Health Monitor performs the following workflow:

1.  Execute HTTP health checks
2.  Execute optional MySQL database connectivity checks
3.  Apply retry logic for transient failures
4.  Compare current state with previous state
5.  Send Discord webhook alerts only on state transitions
6.  Exit with appropriate status code for systemd evaluation

State is persisted locally to prevent alert fatigue.

------------------------------------------------------------------------

## Features

-   HTTP endpoint monitoring
-   MySQL connectivity validation
-   Configurable retry mechanism
-   Structured logging
-   Discord webhook alerting
-   Stateful alert transitions (FAIL → OK recovery support)
-   systemd service integration
-   systemd timer-based automation
-   Automated deployment script

------------------------------------------------------------------------

## Project Structure

    health-monitor/
    │
    ├── health_check.py              # Main monitoring script
    ├── config.yaml                  # Monitoring configuration
    ├── requirements.txt             # Python dependencies
    └── deploy-health-monitor.sh     # Deployment & systemd setup script

------------------------------------------------------------------------

## Configuration

Example configuration (`config.yaml`):

``` yaml
http_endpoints:
  - name: OpenEMR
    url: http://localhost:8080/health
    timeout: 5
    response_time_threshold: 2

database:
  type: mysql
  host: localhost
  port: 3306
  user: root
  password: password
  database: openemr

alerting:
  enabled: true
  platform: discord
  webhook_url: "YOUR_WEBHOOK_URL"

retries: 3
retry_delay: 2
```

------------------------------------------------------------------------

## Stateful Alert Logic

State file location:

    /opt/health-check/state.txt

## Stateful Alert Logic

**State file location:**

    /opt/health-check/state.txt

### Alert Transition Matrix

| Previous State | Current State | Action              |
|----------------|---------------|---------------------|
| OK             | FAIL          | Send failure alert  |
| FAIL           | FAIL          | No alert            |
| FAIL           | OK            | Send recovery alert |
| OK             | OK            | No alert            |

This prevents duplicate alerts and ensures notifications are sent only
when the system state changes.


------------------------------------------------------------------------

## Deployment

``` bash
chmod +x deploy-health-monitor.sh
./deploy-health-monitor.sh
```

The deployment script:

-   Creates `/opt/health-check`
-   Copies application files
-   Creates Python virtual environment (isolated runtime)
-   Installs dependencies
-   Initializes state file
-   Creates systemd service
-   Creates systemd timer
-   Enables and starts timer

------------------------------------------------------------------------

## systemd Configuration

Service:

-   Type: oneshot
-   Exit code reflects health status

Timer:

-   Runs every 60 seconds
-   Automatically triggers the service

------------------------------------------------------------------------

## Service Management

Start service manually:

``` bash
sudo systemctl start health-check.service
```

Check service status:

``` bash
sudo systemctl status health-check.service
```

View logs:

``` bash
sudo journalctl -u health-check.service -n 50 --no-pager
```

List timers:

``` bash
systemctl list-timers --all | grep health-check
```

------------------------------------------------------------------------

## Failure Scenario Demonstration

Scenario executed:

-   HTTP check: PASS
-   Database check: FAIL (connection refused)
-   Previous state: OK
-   Current state: FAIL
-   Failure alert sent to Discord

### Service Status (Failure)

<img width="956" height="317" alt="service-status-db-failure" src="https://github.com/user-attachments/assets/84f58ec3-a2ac-42e5-83ec-4231f10f45ad" />

### Journal Logs (Failure)

<img width="947" height="445" alt="journalctl-db-failure" src="https://github.com/user-attachments/assets/7e832c0d-8eee-49f1-b876-4b2bfdb60578" />

### Discord Alert (Failure)

<img width="470" height="104" alt="db-check-failure-alert" src="https://github.com/user-attachments/assets/7e5d7149-646d-44ba-ab77-4440ae55f9a1" />

------------------------------------------------------------------------

## Recovery Scenario Demonstration

Recovery was triggered by:

1.  Commenting out the `database` section inside:

    `/opt/health-check/config.yaml`

2.  Restarting the service:

``` bash
sudo systemctl restart health-check.service
```

Result:

-   HTTP check: PASS
-   Database check: Disabled
-   Previous state: FAIL
-   Current state: OK
-   Recovery alert sent

### Service Status (Recovery)

<img width="948" height="253" alt="after-commenting-out-db-config" src="https://github.com/user-attachments/assets/01f3266c-0b10-4a49-a3d5-0d636b1c8abf" />

### Journal Logs (Recovery)

<img width="958" height="233" alt="journalctl-health-check-recovered" src="https://github.com/user-attachments/assets/8408eb60-68e3-4ca1-a0f5-eba3cabbab16" />

### Discord Alert (Recovery)

<img width="476" height="152" alt="health-check-recovered1" src="https://github.com/user-attachments/assets/0b790b64-9d7c-4df3-ac71-8b675bca2865" />

------------------------------------------------------------------------

## Exit Codes

-   0 → Healthy
-   1 → Failure detected

systemd evaluates service state using these exit codes.

------------------------------------------------------------------------

## Security Considerations

- Do not commit webhook URLs or database credentials to version control  
- Store sensitive values (database password, webhook URL) in environment variables  
- Use a `.env` file with `python-dotenv` for local development  
- In production, prefer systemd `EnvironmentFile` or external secrets management  
- Run the systemd service as a dedicated non-root system user (e.g., `healthcheck`)  
- Restrict permissions on `/opt/health-check`  
- Protect state file integrity 

