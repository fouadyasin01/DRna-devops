import re

TIMESTAMP_PATTERNS = [
    r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}",        # 2026-02-22 23:23:06
    r"\[\d{2}/\w{3}/\d{4}:\d{2}:\d{2}:\d{2}"       # [10/Oct/2000:13:55:36
]


def extract_timestamp(line):
    for pattern in TIMESTAMP_PATTERNS:
        match = re.search(pattern, line)
        if match:
            return match.group(0)
    return "Unknown"


def parse_log(filepath):
    events = []

    with open(filepath) as f:
        for line in f:
            status_match = re.search(r'" (\d{3}) ', line)
            level_match = re.search(r'\b(ERROR|CRITICAL|WARNING)\b', line)

            if status_match:
                status = int(status_match.group(1))
                if status >= 400:
                    events.append({
                        "timestamp": extract_timestamp(line),
                        "type": f"HTTP {status}",
                        "message": line.strip()
                    })

            elif level_match:
                events.append({
                    "timestamp": extract_timestamp(line),
                    "type": level_match.group(1),
                    "message": line.strip()
                })

    return events
