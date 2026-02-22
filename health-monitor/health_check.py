#!/usr/bin/env python3

import sys
import time
import yaml
import logging
import requests
import argparse
import pymysql


# --------------------------
# Logging Configuration
# --------------------------
def setup_logging(log_file):
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )


# --------------------------
# Alerting (Discord)
# --------------------------
def send_alert(config, failures):
    alert_cfg = config.get("alerting", {})

    if not alert_cfg.get("enabled", False):
        return

    webhook = alert_cfg.get("webhook_url")
    if not webhook:
        logging.warning("Alerting enabled but no webhook_url provided")
        return

    if not failures:
        return

    message_lines = ["Health Check FAILED"]
    for item in failures:
        message_lines.append(f"- {item}")

    payload = {
        "content": "\n".join(message_lines)
    }

    try:
        requests.post(webhook, json=payload, timeout=5)
        logging.info("Alert sent to Discord")
    except Exception as e:
        logging.error("Failed to send alert: %s", e)



# --------------------------
# HTTP Check
# --------------------------
def check_http(endpoint):
    try:
        start = time.time()
        response = requests.get(endpoint["url"], timeout=endpoint["timeout"])
        elapsed = time.time() - start

        if response.status_code != 200:
            return False, f"Status {response.status_code}"

        if elapsed > endpoint["response_time_threshold"]:
            return False, f"Slow response ({elapsed:.2f}s)"

        return True, f"OK ({elapsed:.2f}s)"

    except requests.exceptions.RequestException as e:
        return False, f"Network error: {str(e)}"


# --------------------------
# Database Check
# --------------------------
def check_database(db_config):
    try:
        connection = pymysql.connect(
            host=db_config["host"],
            port=db_config["port"],
            user=db_config["user"],
            password=db_config["password"],
            database=db_config["database"],
            connect_timeout=5
        )

        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")

        connection.close()
        return True, "Database connection OK"

    except Exception as e:
        return False, f"Database error: {str(e)}"


# --------------------------
# Retry Wrapper
# --------------------------
def run_with_retry(func, retries, delay):
    for attempt in range(retries):
        success, message = func()
        if success:
            return success, message
        logging.warning("Retry %d/%d failed: %s", attempt + 1, retries, message)
        time.sleep(delay)

    return False, message


# --------------------------
# Main
# --------------------------
def main(args):
    
    setup_logging(args.log)
    with open(args.config) as f:
        config = yaml.safe_load(f)

    retries = config.get("retries", 1)
    delay = config.get("retry_delay", 1)

    overall_status = True
    failures = []

    # HTTP Checks
    for endpoint in config.get("http_endpoints", []):
        success, message = run_with_retry(
            lambda: check_http(endpoint),
            retries,
            delay
        )

        logging.info("HTTP Check [%s]: %s - %s",
                     endpoint["name"],
                     "PASS" if success else "FAIL",
                     message)

        if not success:
            overall_status = False
            failures.append(f"HTTP [{endpoint['name']}] - {message}")

    # Database Check
    if "database" in config:
        success, message = run_with_retry(
            lambda: check_database(config["database"]),
            retries,
            delay
        )

        logging.info("Database Check: %s - %s",
                     "PASS" if success else "FAIL",
                     message)

        if not success:
            overall_status = False
            failures.append(f"Database - {message}")

    # Send alert if needed
    if not overall_status:
        send_alert(config, failures)

    sys.exit(0 if overall_status else 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Health Check Monitor")
    parser.add_argument("--config", required=True, help="Path to config YAML")
    parser.add_argument("--log", default="health_check.log", help="Log file path (default: health_check.log)")
    args = parser.parse_args()

    main(args)
 
