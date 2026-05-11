from app import app
from unittest.mock import patch


def test_health_endpoint():
    with patch("app.get_read_connection") as mock_db:
        mock_db.return_value.close = lambda: None

        client = app.test_client()
        response = client.get("/health")

        assert response.status_code == 200
        assert response.json["service"] == "medicare-portal"


def test_live_endpoint():
    client = app.test_client()
    response = client.get("/live")

    assert response.status_code == 200
    assert response.json["status"] == "alive"



def test_ready_endpoint():
    with patch("app.get_read_connection") as mock_db:
        mock_db.return_value.close = lambda: None

        client = app.test_client()
        response = client.get("/ready")

        assert response.status_code == 200
        assert response.json["status"] == "ready"
