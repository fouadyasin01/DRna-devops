from unittest.mock import patch

from app.services.routing import (
    route_incident
)


@patch(
    "app.services.routing.send_slack_notification"
)
def test_critical_alert_routes_to_slack(
    mock_slack
):

    incident = {
        "severity": "critical"
    }

    route_incident(incident)

    mock_slack.assert_called_once()
