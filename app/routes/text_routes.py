# app/routes/text_routes.py
from fastapi import APIRouter
from app.schemas.text_schemas import SimplifyRequest, SummarizeRequest, SimpleTextResponse
from app.agents.simplify_agent import simplify_text
from app.agents.summarize_agent import summarize_text

router = APIRouter(prefix="/text", tags=["text"])

@router.post("/simplify", response_model=SimpleTextResponse)
def simplify(req: SimplifyRequest):
    simplified = simplify_text(req.text, level=req.level)
    return SimpleTextResponse(
        original_text=req.text,
        processed_text=simplified,
        mode="simplified"
    )

@router.post("/summarize", response_model=SimpleTextResponse)
def summarize(req: SummarizeRequest):
    summary = summarize_text(req.text, max_sentences=req.max_sentences)
    return SimpleTextResponse(
        original_text=req.text,
        processed_text=summary,
        mode="summary"
    )
