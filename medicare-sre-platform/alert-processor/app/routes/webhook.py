from fastapi import APIRouter

from app.models.grafana import GrafanaWebhookPayload
from app.services.enrichment import query_loki
from app.services.dedup import is_duplicate
from app.services.routing import route_incident

router = APIRouter()


@router.post("/webhook/grafana")
async def grafana_webhook(payload: GrafanaWebhookPayload):

    print(f"Received {len(payload.alerts)} alerts")

    for alert in payload.alerts:

        print("===================================")

        print(f"Status: {alert.status}")

        print(
            f"Alert: {alert.labels.get('alertname')}"
        )

        print(
            f"Namespace: {alert.labels.get('namespace')}"
        )

        print(
            f"Severity: {alert.labels.get('severity')}"
        )

        print(
            f"Fingerprint: {alert.fingerprint}"
        )

        if is_duplicate(alert.fingerprint):

            print(
                f"Duplicate alert suppressed: {alert.fingerprint}"
            )

            continue

        logs = query_loki(
            alert.labels.get("namespace")
        )

        print(
            f"Recent Loki logs ({len(logs)} found):"
        )

        if not logs:

            print("No recent ERROR logs found")

        for log in logs:

            print(log)

        incident = {
            "status": alert.status,

            "alert_name": (
                alert.labels.get("alertname")
            ),

            "severity": (
                alert.labels.get("severity")
            ),

            "namespace": (
                alert.labels.get("namespace")
            ),

            "environment": (
                alert.labels.get("environment")
            ),

            "slo": (
                alert.labels.get("slo")
            ),

            "burn_type": (
                alert.labels.get("burn_type")
            ),

            "summary": (
                alert.annotations.get("summary")
            ),

            "description": (
                alert.annotations.get("description")
            ),

            "fingerprint": (
                alert.fingerprint
            ),

            "dashboard_url": (
                alert.annotations.get(
                    "dashboard_url"
                )
            ),

            "silence_url": (
                alert.silenceURL
            ),

            "logs": logs
        }

        route_incident(incident)

    return {
        "status": "processed",
        "alerts_received": len(payload.alerts)
    }