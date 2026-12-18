from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_version():
    response = client.get("/version")

    assert response.status_code == 200
    assert "version" in response.json()
    assert "model" in response.json()


def test_empty_request():
    response = client.post(
        "/ask",
        json={"text": ""}
    )

    assert response.status_code == 400


def test_successful_ask():
    with patch("app.main.ask") as mock_ask:
        mock_ask.return_value = (
            "Gandalf is a wizard.",
            []
        )

        response = client.post(
            "/ask",
            json={"text": "Who is Gandalf?"}
        )

        assert response.status_code == 200

        data = response.json()

        assert "request_id" in data
        assert data["version"] == "candidate"
        assert data["answer"] == "Gandalf is a wizard."