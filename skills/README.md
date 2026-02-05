# Skills Directory

This directory defines runtime skills used by Chimera agents. Each skill is a
small Python module that exposes a single function with a documented I/O
contract.

Required skills (stubs included):

- `skill_download_youtube.download_video(url: str, resolution: str) -> dict`
  - Returns `{"file_path": str, "metadata": {...}}`.
- `skill_transcribe_audio.transcribe_audio(audio_path: str) -> dict`
  - Returns `{"transcript": str, "language": str, "segments": [...]}`.
- `skill_publish_openclaw.publish_status(payload: dict) -> bool`
  - Returns `True` on success.

Implementations must avoid side effects in tests; CI will run tests inside
Docker.
