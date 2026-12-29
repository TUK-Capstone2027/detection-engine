from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

TEXT = "홍길동 고객에게 서울시 강남구로 보낼 메일 써줘"


def test_ner_returns_spec_example():
    response = client.post("/v1/ner", json={"text": TEXT})
    assert response.status_code == 200
    assert response.json() == {
        "entities": [
            {
                "type": "PERSON",
                "start": 0,
                "end": 3,
                "text": "홍길동",
                "score": 0.98,
                "source": "NER",
            },
            {
                "type": "ADDRESS",
                "start": 9,
                "end": 16,
                "text": "서울시 강남구",
                "score": 0.91,
                "source": "NER",
            },
        ]
    }


def test_ner_position_matches_text():
    response = client.post("/v1/ner", json={"text": TEXT})
    for entity in response.json()["entities"]:
        assert TEXT[entity["start"] : entity["end"]] == entity["text"]


def test_ner_requires_text():
    response = client.post("/v1/ner", json={})
    assert response.status_code == 422
