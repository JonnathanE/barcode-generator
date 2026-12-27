import pytest
from fastapi.testclient import TestClient

from app import __version__
from app.main import app

client = TestClient(app)


@pytest.mark.parametrize("path", ["/health", "/api/v1/status"])
def test_health_returns_ok_and_version(path: str) -> None:
    response = client.get(path)

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": __version__}
