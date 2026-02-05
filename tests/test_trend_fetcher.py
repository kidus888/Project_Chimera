import pytest

def test_trend_data_structure():
    """
    The Trend Fetcher must return data matching the API contract
    defined in specs/technical.md
    """

    from agents.trend_fetcher import fetch_trends  # DOES NOT EXIST YET

    trends = fetch_trends()

    assert isinstance(trends, list)

    required_keys = {
        "trend_id",
        "platform",
        "title",
        "url",
        "engagement_score",
        "timestamp"
    }

    for trend in trends:
        assert required_keys.issubset(trend.keys())

    # TDD: expect multiple trends; agents should populate a larger result set.
    assert len(trends) >= 3, "Expected at least 3 trends (TDD failure until implemented)"
