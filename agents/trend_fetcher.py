"""Minimal trend fetcher stub used by tests.

Provides `fetch_trends()` that returns a list of dicts matching the contract
expected by `tests/test_trend_fetcher.py`.
"""
from datetime import datetime, timezone
import uuid

def fetch_trends():
    """Return a small list of trend dicts with required keys.

    Keys required by tests:
      - trend_id
      - platform
      - title
      - url
      - engagement_score
      - timestamp
    """
    now = datetime.now(timezone.utc).isoformat()
    # Return a small sample of trends (TDD placeholder: agents should populate)
    trends = []
    for i in range(3):
        trends.append(
            {
                "trend_id": str(uuid.uuid4()),
                "platform": "example" if i == 0 else f"platform_{i}",
                "title": f"Example Trend {i+1}",
                "url": f"https://example.com/trend/{i+1}",
                "engagement_score": float(42 + i),
                "timestamp": now,
            }
        )

    return trends
