# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import health, ocr_routes, text_routes

app = FastAPI(
    title="VisionEase - Accessibility Assistant",
    description="AI-powered assistant for blind & dyslexic users.",
    version="0.1.0",
)

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # during dev, you can restrict later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(health.router)
app.include_router(ocr_routes.router)
app.include_router(text_routes.router)

@app.get("/")
def root():
    return {"message": "Welcome to VisionEase API"}
