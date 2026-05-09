import requests
from datetime import datetime, timedelta


LOKI_URL = "http://loki.monitoring.svc.cluster.local:3100"


def query_loki(namespace: str):

    end = datetime.utcnow()
    start = end - timedelta(minutes=5)

    query = f'{{namespace="{namespace}"}} |= "ERROR"'

    response = requests.get(
        f"{LOKI_URL}/loki/api/v1/query_range",
        params={
            "query": query,
            "start": int(start.timestamp() * 1e9),
            "end": int(end.timestamp() * 1e9),
            "limit": 5
        },
        timeout=5
    )

    if response.status_code != 200:
        return []

    data = response.json()

    results = data.get("data", {}).get("result", [])

    logs = []

    for stream in results:

        for value in stream.get("values", []):

            logs.append(value[1])

    return logs
