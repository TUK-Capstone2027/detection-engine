from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.ner.router import router as ner_router
from app.rag.router import router as rag_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 모델은 요청마다 올리면 느려서, 서버가 시작할 때 여기서 한 번만 올림
    yield


app = FastAPI(title="detection-engine", lifespan=lifespan)
app.include_router(ner_router)
app.include_router(rag_router)


@app.get("/health")
def health():
    return {"status": "ok"}
