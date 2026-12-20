from enum import StrEnum

from app.schemas.base import CamelModel


# 탐지 유형 코드, gateway common.detection.DetectionType과 같은 값 유지
class DetectionType(StrEnum):
    PERSON = "PERSON"
    PHONE = "PHONE"
    RRN = "RRN"  # 주민번호
    EMAIL = "EMAIL"
    CARD = "CARD"
    ACCOUNT = "ACCOUNT"
    ADDRESS = "ADDRESS"
    ORG = "ORG"
    CONFIDENTIAL = "CONFIDENTIAL"


# 어느 탐지 단계에서 찾았는지
class DetectionSource(StrEnum):
    REGEX = "REGEX"
    DICTIONARY = "DICTIONARY"
    NER = "NER"
    RAG = "RAG"


# 탐지 구간, start 포함 end 미포함
# 위치는 코드포인트 기준 -> 파이썬 str 인덱스와 같아서 text[start:end]로 바로 자름
class DetectionSpan(CamelModel):
    type: DetectionType
    start: int
    end: int
    text: str
    score: float
    source: DetectionSource
