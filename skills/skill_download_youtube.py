"""Minimal skill stub for downloading a video (no real network I/O).

Used only to satisfy test interface expectations.
"""
import os
from typing import Dict

def download_video(url: str, resolution: str = "720p") -> Dict:
    """Return a dict containing `file_path` and `metadata` keys.

    This is a non-networking placeholder used by tests. It mimics the
    expected return shape without performing real downloads.
    """
    # Simulate an output file path
    tmp_dir = os.getenv("TMPDIR", "/tmp")
    file_path = os.path.join(tmp_dir, "example_video.mp4")

    metadata = {
        "url": url,
        "resolution": resolution,
        "file_size": 123456,  # placeholder
    }

    return {"file_path": file_path, "metadata": metadata}
