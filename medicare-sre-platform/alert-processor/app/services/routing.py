import json
import os
import requests


SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL", "")

def send_slack_notification(incident):

    if not SLACK_WEBHOOK_URL:
        print("[Warning] SLACK_WEBHOOK_URL is not configured")
        return


    logs = incident.get("logs", [])

    formatted_logs = "\n".join(logs)

    if not formatted_logs:

        formatted_logs = (
            "No recent ERROR logs found"
        )

    message = {
        "text": (
            "🚨 *SRE INCIDENT RECEIVED*\n\n"

            f"*Alert:* "
            f"{incident['alert_name']}\n"

            f"*Severity:* "
            f"{incident['severity']}\n"

            f"*Status:* "
            f"{incident['status']}\n"

            f"*Namespace:* "
            f"{incident['namespace']}\n"

            f"*Environment:* "
            f"{incident.get('environment')}\n\n"

            f"*Summary:*\n"
            f"{incident.get('summary')}\n\n"

            f"*Description:*\n"
            f"{incident.get('description')}\n\n"

            f"*Fingerprint:* "
            f"{incident['fingerprint']}\n\n"

            f"*Silence URL:*\n"
            f"{incident.get('silence_url')}\n\n"

            f"*Recent Loki Logs:*\n"
            f"```{formatted_logs}```"
        )
    }

    response = requests.post(
        SLACK_WEBHOOK_URL,
        json=message,
        timeout=10
    )

    print(
        f"Slack notification sent: "
        f"{response.status_code}"
    )


def route_incident(incident):

    severity = incident["severity"]

    print("===================================")

    print("ROUTED INCIDENT")

    print(
        json.dumps(
            incident,
            indent=2
        )
    )

    if severity == "critical":

        print(
            "[PagerDuty] Critical incident routed"
        )

        send_slack_notification(
            incident
        )

    elif severity == "warning":

        print(
            "[Slack] Warning incident routed"
        )

        send_slack_notification(
            incident
        )

    else:

        print(
            "[Info] No routing rule matched"
        )
