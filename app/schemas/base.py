from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


# 파이썬 필드는 snake_case, JSON은 camelCase로 주고받음
class CamelModel(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        validate_by_name=True,
        validate_by_alias=True,
        serialize_by_alias=True,
    )
