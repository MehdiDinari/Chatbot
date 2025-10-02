from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from .config import settings
from .ingest import ingest
from .qa import answer_question

app = FastAPI(title="BookBot FR/EN (Local)", version="1.1.0")

class IngestReq(BaseModel):
    paths: List[str]
    index_path: Optional[str] = settings.index_path
    store_path: Optional[str] = settings.store_path

class AskReq(BaseModel):
    question: str
    k: int = 6
    use_rerank: bool = True
    provider: str = "local"  # local par défaut

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ingest")
def ingest_endpoint(req: IngestReq):
    res = ingest(req.paths, req.index_path, req.store_path)
    return res

@app.post("/ask")
def ask_endpoint(req: AskReq):
    res = answer_question(settings.store_path, settings.index_path, req.question, k=req.k, use_rerank=req.use_rerank, provider=req.provider)
    return res
