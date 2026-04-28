from prometheus_client import start_http_server, Counter, Gauge, Histogram
import time
import random
import threading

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
    start = time.time()

    # normal requests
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

# --------------------------------
# Worker
# --------------------------------

def worker():
    current_sessions = 8
    ACTIVE_SESSIONS.set(current_sessions)

    while True:
        # gradual user activity changes
        change = random.randint(-2, 3)
        current_sessions += change

        # keep realistic range
        current_sessions = max(5, min(current_sessions, 25))

        ACTIVE_SESSIONS.set(current_sessions)

        # more sessions = more requests
        requests_count = current_sessions * random.randint(1, 3)

        for _ in range(requests_count):
            simulate_request()

        time.sleep(1)

# --------------------------------
# Main
# --------------------------------

if __name__ == "__main__":
    print("MediCare+ Exporter running on :9105/metrics")

    start_http_server(9105)

    thread = threading.Thread(target=worker)
    thread.daemon = True
    thread.start()

    while True:
        time.sleep(60)