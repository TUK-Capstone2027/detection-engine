"""RAG 검색 요청, 응답 스키마"""

from pydantic import Field

from app.schemas.base import CamelModel


class RagSearchRequest(CamelModel):
    tenant_id: str
    text: str
    top_k: int = Field(default=3, ge=1, le=10)


# start, end, text는 등록 문서가 아니라 입력 문장 기준
class RagMatch(CamelModel):
    start: int
    end: int
    text: str
    document_id: int
    document_title: str
    chunk_id: int
    similarity: float


class RagSearchResponse(CamelModel):
    matches: list[RagMatch]
