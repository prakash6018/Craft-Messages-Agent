# transcribe.py — Voice-to-text using OpenAI's Whisper API.
# Accepts an audio file path and returns the transcript as a string.

from __future__ import annotations

from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

SUPPORTED_FORMATS = {".mp3", ".mp4", ".m4a", ".wav", ".webm", ".mpeg", ".mpga", ".oga", ".ogg"}


def transcribe(file_path: str) -> str:
    """Transcribe an audio file using OpenAI Whisper and return the text."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Audio file not found: {file_path}")

    if path.suffix.lower() not in SUPPORTED_FORMATS:
        raise ValueError(
            f"Unsupported format '{path.suffix}'. "
            f"Supported: {', '.join(sorted(SUPPORTED_FORMATS))}"
        )

    client = OpenAI()

    with open(path, "rb") as audio:
        result = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio,
            response_format="text",
        )

    return result.strip()
