from prometheus_client import start_http_server, Counter, Gauge, Histogram
import time
import random
import threading
import logging

# --------------------------------
# Logging
# --------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# --------------------------------
# Metrics
# --------------------------------

REQUESTS_TOTAL = Counter(
    "medicare_requests_total",
    "Total successful requests handled by MediCare+"
)

FAILED_REQUESTS = Counter(
    "medicare_failed_requests_total",
    "Total failed requests handled by MediCare+"
)

ACTIVE_SESSIONS = Gauge(
    "medicare_active_sessions",
    "Current active patient sessions"
)

REQUEST_LATENCY = Histogram(
    "medicare_request_duration_seconds",
    "Request processing duration in seconds"
)

# --------------------------------
# Simulate Requests
# --------------------------------

def simulate_request():
    try:
        duration = random.uniform(0.1, 0.8)

        # occasional slow requests
        if random.randint(1, 8) == 1:
            duration += random.uniform(0.5, 1.5)

        time.sleep(duration)

        # 10% failures
        if random.randint(1, 10) == 1:
            FAILED_REQUESTS.inc()
        else:
            REQUESTS_TOTAL.inc()

        REQUEST_LATENCY.observe(duration)

    except Exception as e:
        logging.error(f"simulate_request failed: {e}")

# --------------------------------
# Worker
# --------------------------------

def worker():
    current_sessions = 8
    ACTIVE_SESSIONS.set(current_sessions)

    while True:
        try:
            # simulate user activity changes
            change = random.randint(-2, 3)
            current_sessions += change

            current_sessions = max(5, min(current_sessions, 25))
            ACTIVE_SESSIONS.set(current_sessions)

            # generate requests
            requests_count = current_sessions * random.randint(1, 3)

            for _ in range(requests_count):
                simulate_request()

            time.sleep(1)

        except Exception as e:
            logging.error(f"Worker loop failed: {e}")
            time.sleep(1)  # avoid crash loop

# --------------------------------
# Main
# --------------------------------

if __name__ == "__main__":
    logging.info("MediCare+ Exporter running on :9105/metrics")

    # Start Prometheus metrics server
    start_http_server(9105)

    # Start worker thread
    thread = threading.Thread(target=worker, daemon=True)
    thread.start()

    # Keep main thread alive
    while True:
        time.sleep(60)