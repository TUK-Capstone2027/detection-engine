from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# 실행 위치와 상관없이 레포 루트의 .env를 읽음
ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        env_ignore_empty=True,  # 값을 비워 두면 안 넣은 걸로 보고 기본값 사용
        extra="ignore",  # .env에 여기 없는 변수가 있어도 에러 안 냄
    )

    # infra 기본값, gateway의 DB_URL(jdbc:...)과 형식이 달라서 이름도 다름
    database_url: str = "postgresql://capstone:change-me@localhost:5432/capstone"


@lru_cache
def get_settings() -> Settings:
    return Settings()
