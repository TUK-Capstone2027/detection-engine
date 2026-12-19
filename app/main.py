from fastapi import FastAPI

app = FastAPI(title="detection-engine")


@app.get("/health")
def health():
    return {"status": "ok"}
