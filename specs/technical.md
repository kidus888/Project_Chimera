# Technical Specifications

API Contracts

1) Trend fetcher (`agents.trend_fetcher.fetch_trends()`)

Return: list of trend objects. Each object contains:

- `trend_id` (string)
- `platform` (string)
- `title` (string)
- `url` (string)
- `engagement_score` (number)
- `timestamp` (ISO8601 string)

2) Skill: `download_video(url: str, resolution: str) -> dict`

Return shape:

{
  "file_path": "...",
  "metadata": {"url": "...", "resolution": "...", "file_size": int}
}

3) Skill: `transcribe_audio(audio_path: str) -> dict`

Return shape:

{
  "transcript": "...",
  "language": "en",
  "segments": [{"start": float, "end": float, "text": "..."}]
}

Database Schema (example)

- Table `videos`:
  - id (uuid)
  - source_url (text)
  - file_path (text)
  - duration_seconds (float)
  - created_at (timestamp)
# Technical Specification

## Agent API Contracts

### Task Input (Planner → Worker)
```json
{
  "task_id": "uuid",
  "task_type": "generate_content | reply | transact",
  "priority": "high | medium | low",
  "context": {
    "goal": "string",
    "persona_rules": ["string"],
    "resources": ["mcp://resource/path"]
  }
}
