import json
from pathlib import Path

from fastapi.testclient import TestClient

from src.adapters.inbound.api.main import create_app


def test_ingest_postings_endpoint() -> None:
    app = create_app()
    client = TestClient(app)
    payload = {"items": json.loads(Path("tests/fixtures/sample_postings.json").read_text(encoding="utf-8"))[:2]}

    response = client.post("/api/v1/postings/ingest", json=payload)

    assert response.status_code == 201
    assert response.json()["ingested"] == 2
