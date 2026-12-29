"""NER 요청, 응답 스키마"""

from app.schemas.base import CamelModel
from app.schemas.detection import DetectionSpan


class NerRequest(CamelModel):
    text: str


class NerResponse(CamelModel):
    entities: list[DetectionSpan]
