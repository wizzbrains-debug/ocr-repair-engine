from fastapi import FastAPI
from pydantic import BaseModel
from ocr_engine import clean_text

app = FastAPI(title="OCR Repair Engine")

class OCRRequest(BaseModel):
    text: str
    domain: str = "cosmetic"

@app.post("/clean")
def clean_ocr_text(payload: OCRRequest):
    result = clean_text(payload.text, domain=payload.domain)

    return {
        "original": result.original_text,
        "cleaned": result.cleaned_text,
        "confidence": result.confidence,
        "metadata": result.metadata
    }
