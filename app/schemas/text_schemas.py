# app/schemas/text_schemas.py
from pydantic import BaseModel

class SimplifyRequest(BaseModel):
    text: str
    level: str = "simple"  # simple / very_simple

class SummarizeRequest(BaseModel):
    text: str
    max_sentences: int = 3

class SimpleTextResponse(BaseModel):
    original_text: str
    processed_text: str
    mode: str  # "simplified" or "summary"
