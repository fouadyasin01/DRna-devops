from app import create_app


def test_health_endpoint():
    app = create_app()
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_live_endpoint():
    app = create_app()
    client = app.test_client()

    response = client.get("/live")

    assert response.status_code == 200
    assert response.json["status"] == "alive"


def test_ready_endpoint():
    app = create_app()
    client = app.test_client()

    response = client.get("/ready")

    assert response.status_code == 200
    assert response.json["status"] == "ready"