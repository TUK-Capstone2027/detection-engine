"""RAG 유사도 검색 API"""

from fastapi import APIRouter

from app.rag.schemas import RagMatch, RagSearchRequest, RagSearchResponse

router = APIRouter(prefix="/v1/rag", tags=["rag"])

# 검색을 붙이기 전까지 쓰는 가짜 응답, 노션 API 명세의 예시와 같은 값
FAKE_RESPONSE = RagSearchResponse(
    matches=[
        RagMatch(
            start=0,
            end=27,
            text="원가는 개당 3,200원이고 마진율은 18%입니다",
            document_id=12,
            document_title="2027 원가표",
            chunk_id=341,
            similarity=0.87,
        )
    ]
)


@router.post("/search")
def search_documents(request: RagSearchRequest) -> RagSearchResponse:
    """등록 문서와 비슷한 문장을 찾는다. 지금은 입력과 상관없이 명세 예시를 돌려준다."""
    return FAKE_RESPONSE
