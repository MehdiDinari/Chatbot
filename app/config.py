from pydantic import BaseModel
from typing import Optional, List
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseModel):
    embedding_model: str = "sentence-transformers/distiluse-base-multilingual-cased-v2"
    cross_encoder_model: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"
    index_path: str = "models/bookbot.faiss"
    store_path: str = "models/store.json"
    openai_api_key: Optional[str] = os.getenv("OPENAI_API_KEY")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    max_chunk_chars: int = 1000
    chunk_overlap: int = 120
    device: str = os.getenv("DEVICE", "cpu")

settings = Settings()
