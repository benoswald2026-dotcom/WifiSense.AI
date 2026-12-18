"""FastAPI app: the server's front door."""
from fastapi import FastAPI
from pydantic import BaseModel

from supervisor import analyze

app = FastAPI(title="WiFiSense AI server")


class Stats(BaseModel):
    device: str
    window_seconds: int
    networks: list[dict]


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/analyze")
def analyze_endpoint(stats: Stats):
    return analyze(stats.model_dump())
