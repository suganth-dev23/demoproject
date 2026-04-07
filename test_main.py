# name=test_main.py
import hashlib
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_generate_valid_text():
    payload = {"text": "Hello, Suganth!"}
    expected_checksum = hashlib.sha256(payload["text"].encode("utf-8")).hexdigest()

    response = client.post("/generate", json=payload)
    assert response.status_code == 200

    data = response.json()
    # response fields
    assert data["checksum"] == expected_checksum
    assert data["text_length"] == len(payload["text"])
    assert data["welcome_note"].startswith("Welcome Suganth")
    assert "timestamp" in data


def test_generate_empty_text():
    payload = {"text": ""}
    expected_checksum = hashlib.sha256(b"").hexdigest()

    response = client.post("/generate", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["checksum"] == expected_checksum
    assert data["text_length"] == 0
    assert "Welcome Suganth" in data["welcome_note"]


def test_generate_missing_field_returns_422():
    # Missing required field should produce 422 Unprocessable Entity
    response = client.post("/generate", json={})
    assert response.status_code == 422
