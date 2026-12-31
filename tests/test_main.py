from hashlib import sha256

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_generate_returns_tokens_and_checksum() -> None:
    text = "hello from FastAPI"

    response = client.post("/generate", json={"text": text})

    assert response.status_code == 200
    assert response.json() == {
        "tokens": ["hello", "from", "FastAPI"],
        "checksum": sha256(text.encode("utf-8")).hexdigest(),
    }


def test_generate_accepts_empty_text() -> None:
    response = client.post("/generate", json={"text": ""})

    assert response.status_code == 200
    assert response.json() == {
        "tokens": [],
        "checksum": sha256(b"").hexdigest(),
    }


def test_generate_requires_text_field() -> None:
    response = client.post("/generate", json={})

    assert response.status_code == 422


def test_welcome_message_is_personalized() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "Dhananjay" in response.json()["message"]
