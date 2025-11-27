# app/routes/ocr_routes.py
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.agents.ocr_agent import extract_text_from_image

router = APIRouter(prefix="/ocr", tags=["ocr"])

@router.post("/image")
async def ocr_image(file: UploadFile = File(...)):
    if file.content_type not in ["image/jpeg", "image/png", "image/jpg"]:
        raise HTTPException(status_code=400, detail="Only JPEG/PNG images are supported.")
    image_bytes = await file.read()
    text = extract_text_from_image(image_bytes)
    return {"extracted_text": text}
