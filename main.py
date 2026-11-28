"""
TOPAZX AI processing API starter.

This API intentionally refuses to pretend to enhance video when model binaries
are not installed. Deploy on a GPU server, install FFmpeg + Real-ESRGAN, then
extend the pipeline with GFPGAN/RIFE. See README.md.
"""
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import shutil, tempfile, subprocess, uuid

app = FastAPI(title="TOPAZX AI API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict to your published site URL before public deployment.
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"name": "TOPAZX AI", "status": "online", "engine": "not_configured",
            "message": "API is running. Install and configure AI models before processing."}

@app.post("/enhance")
async def enhance(
    file: UploadFile = File(...),
    model: str = Form("realesrgan"),
    scale: int = Form(2),
    strength: float = Form(0.65),
):
    # Safety limits for this starter. Tune only after provisioning sufficient storage.
    if scale not in (2, 4):
        raise HTTPException(400, "Scale must be 2 or 4.")
    if not 0.1 <= strength <= 1:
        raise HTTPException(400, "Strength must be between 0.1 and 1.")
    if model not in ("realesrgan", "gfpgan", "combined"):
        raise HTTPException(400, "Unknown workflow.")
    raise HTTPException(
        501,
        "AI engine is not installed yet. This starter API is a connection point, "
        "not a fake enhancer. Deploy the model pipeline described in README.md."
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
