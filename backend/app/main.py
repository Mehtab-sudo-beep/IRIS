from fastapi import FastAPI, UploadFile, File
import shutil
import os

from app.services.whisper_service import transcribe_audio

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "IRIS backend running"}


@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):

    upload_dir = "uploads"
    os.makedirs(upload_dir, exist_ok=True)

    file_path = f"{upload_dir}/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    transcript = transcribe_audio(file_path)

    return {
        "filename": file.filename,
        "transcript": transcript
    }