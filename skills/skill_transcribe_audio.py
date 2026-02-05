"""Skill stub: transcribe audio to a structured transcript.

This is a placeholder that defines the I/O contract but does not perform
real transcription. Implementations should replace the stub with real logic.
"""
from typing import Dict, List

def transcribe_audio(audio_path: str) -> Dict:
    """Return a transcript dict with `transcript`, `language`, and `segments`.

    segments: list of {start, end, text}
    """
    # Placeholder: no real transcription
    return {
        "transcript": "",
        "language": "en",
        "segments": [],
    }
