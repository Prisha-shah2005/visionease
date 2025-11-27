# app/agents/ocr_agent.py
from PIL import Image
import pytesseract
from io import BytesIO

def extract_text_from_image(image_bytes: bytes) -> str:
    """
    Takes raw image bytes and returns extracted text using OCR.
    """
    image = Image.open(BytesIO(image_bytes))
    text = pytesseract.image_to_string(image)
    return text.strip()
