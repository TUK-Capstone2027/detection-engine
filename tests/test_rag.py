import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

TEXT = "원가는 개당 3,200원이고 마진율은 18%입니다"


def test_rag_search_returns_spec_example():
    response = client.post("/v1/rag/search", json={"tenantId": "t-demo", "text": TEXT, "topK": 3})
    assert response.status_code == 200
    assert response.json() == {
        "matches": [
            {
                "start": 0,
                "end": 27,
                "text": TEXT,
                "documentId": 12,
                "documentTitle": "2027 원가표",
                "chunkId": 341,
                "similarity": 0.87,
            }
        ]
    }


def test_rag_search_uses_default_top_k():
    response = client.post("/v1/rag/search", json={"tenantId": "t-demo", "text": TEXT})
    assert response.status_code == 200


# 고객사 ID 없이 검색하면 다른 고객사 문서와 비교될 수 있어서 반드시 막아야 함
def test_rag_search_requires_tenant_id():
    response = client.post("/v1/rag/search", json={"text": TEXT})
    assert response.status_code == 422


@pytest.mark.parametrize("top_k", [0, 11])
def test_rag_search_rejects_top_k_out_of_range(top_k):
    response = client.post(
        "/v1/rag/search", json={"tenantId": "t-demo", "text": TEXT, "topK": top_k}
    )
    assert response.status_code == 422
