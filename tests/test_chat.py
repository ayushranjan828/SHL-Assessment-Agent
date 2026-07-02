from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "ok"
    }


def test_chat_endpoint():

    payload = {
        "messages": [
            {
                "role": "user",
                "content": "I need an assessment"
            }
        ]
    }

    response = client.post(
        "/chat",
        json=payload,
    )

    assert response.status_code == 200

    body = response.json()

    assert "reply" in body

    assert "recommendations" in body

    assert "end_of_conversation" in body


def test_chat_schema():

    payload = {
        "messages": [
            {
                "role": "user",
                "content": "Hiring Java developer"
            }
        ]
    }

    response = client.post(
        "/chat",
        json=payload,
    )

    body = response.json()

    assert isinstance(
        body["reply"],
        str,
    )

    assert isinstance(
        body["recommendations"],
        list,
    )

    assert isinstance(
        body["end_of_conversation"],
        bool,
    )


def test_invalid_request():

    payload = {}

    response = client.post(
        "/chat",
        json=payload,
    )

    assert response.status_code == 422


def test_empty_messages():

    payload = {
        "messages": []
    }

    response = client.post(
        "/chat",
        json=payload,
    )

    # Depending on conversation.py
    # this may be 200 or 422.
    assert response.status_code in [
        200,
        422,
    ]