import json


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

    elif severity == "warning":

        print(
            "[Slack] Warning incident routed"
        )

    else:

        print(
            "[Info] No routing rule matched"
        )