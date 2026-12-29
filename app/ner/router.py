"""NER API"""

from fastapi import APIRouter

from app.ner.schemas import NerRequest, NerResponse
from app.schemas.detection import DetectionSource, DetectionSpan, DetectionType

router = APIRouter(prefix="/v1", tags=["ner"])

# 모델을 붙이기 전까지 쓰는 가짜 응답, 노션 API 명세의 예시와 같은 값
FAKE_RESPONSE = NerResponse(
    entities=[
        DetectionSpan(
            type=DetectionType.PERSON,
            start=0,
            end=3,
            text="홍길동",
            score=0.98,
            source=DetectionSource.NER,
        ),
        DetectionSpan(
            type=DetectionType.ADDRESS,
            start=9,
            end=16,
            text="서울시 강남구",
            score=0.91,
            source=DetectionSource.NER,
        ),
    ]
)


@router.post("/ner")
def detect_entities(request: NerRequest) -> NerResponse:
    """문장에서 이름, 주소, 기관을 찾는다. 지금은 입력과 상관없이 명세 예시를 돌려준다."""
    return FAKE_RESPONSE
