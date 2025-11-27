# app/agents/orchestrator.py
from app.agents.ocr_agent import extract_text_from_image
from app.agents.simplify_agent import simplify_text
from app.agents.summarize_agent import summarize_text

def process_image_and_simplify(image_bytes: bytes, level: str = "simple") -> str:
    extracted = extract_text_from_image(image_bytes)
    simplified = simplify_text(extracted, level=level)
    return simplified
