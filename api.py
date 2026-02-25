# api.py — FastAPI backend for the Founder Messaging Agent.
# Wraps the existing run() pipeline and exposes it as a REST endpoint
# that the React frontend consumes.

from __future__ import annotations

import os
import tempfile
import traceback

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from run import run, SAMPLE_TOPICS
from transcribe import SUPPORTED_FORMATS, transcribe

app = FastAPI(title="Founder Messaging Agent API")

# Allow all origins so the frontend can reach the API regardless of port
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Request / Response schemas ───────────────────────────────────────────────

class TopicRequest(BaseModel):
    topic: str


class AgentResponse(BaseModel):
    core_insight: str
    customers: str
    partners: str
    community: str
    investors: str
    formatted_emails: str
    formatted_social: str
    formatted_investor_updates: str


class AudioAgentResponse(AgentResponse):
    transcript: str


# ── Routes ───────────────────────────────────────────────────────────────────

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/samples")
def get_samples():
    """Return the built-in sample topics so the UI can offer quick-start options."""
    return {key: value for key, value in SAMPLE_TOPICS.items()}


@app.post("/generate", response_model=AgentResponse)
def generate(req: TopicRequest):
    """Run the full 4-node agent pipeline for the given topic."""

    topic = req.topic.strip()
    if not topic:
        raise HTTPException(status_code=400, detail="Topic cannot be empty.")

    try:
        result = run(topic)
        return AgentResponse(**result)
    except Exception as exc:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(exc))


MAX_AUDIO_SIZE = 25 * 1024 * 1024  # 25 MB — Whisper API limit


@app.post("/generate-from-audio", response_model=AudioAgentResponse)
async def generate_from_audio(file: UploadFile = File(...)):
    """Accept an audio upload, transcribe it, and run the full pipeline."""

    # Validate file extension
    _, ext = os.path.splitext(file.filename or "")
    if ext.lower() not in SUPPORTED_FORMATS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported audio format '{ext}'. Supported: {', '.join(sorted(SUPPORTED_FORMATS))}",
        )

    # Read and validate file size
    content = await file.read()
    if len(content) > MAX_AUDIO_SIZE:
        raise HTTPException(status_code=400, detail="Audio file exceeds 25 MB limit.")

    # Save to temp file (transcribe() expects a file path)
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=ext.lower()) as tmp:
            tmp.write(content)
            tmp_path = tmp.name

        transcript = transcribe(tmp_path)
    except Exception as exc:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Transcription failed: {exc}")
    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.unlink(tmp_path)

    if not transcript.strip():
        raise HTTPException(status_code=400, detail="Could not extract any text from the audio.")

    # Run the pipeline with the transcript
    try:
        result = run(transcript)
        return AudioAgentResponse(transcript=transcript, **result)
    except Exception as exc:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(exc))
