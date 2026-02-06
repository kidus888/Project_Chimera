"""
A worker agent that fetches trends when instructed by a task.
"""
import sys
import os
from datetime import datetime, timezone
import uuid

# Add the project root to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.chimera.core.worker import Worker
from src.chimera.core.models import TaskInput

class TrendFetcherWorker(Worker):
    """
    A worker that fetches trends when it receives a task with a goal
    containing 'fetch trends'.
    """
    def handle_task(self, task: TaskInput):
        """Processes tasks and fetches trends if the goal matches."""
        if "fetch trends" in task.goal.lower():
            print(f"Handling task {task.task_id}: Fetching trends...")
            trends = self._fetch_trends()
            print("Fetched trends:")
            for trend in trends:
                print(f"- {trend['title']}")
        else:
            print(f"Skipping task {task.task_id}: Goal '{task.goal}' is not for this worker.")

    def _fetch_trends(self):
        """Return a small list of trend dicts with required keys."""
        now = datetime.now(timezone.utc).isoformat()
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

if __name__ == "__main__":
    worker = TrendFetcherWorker()
    print("TrendFetcherWorker starting...")
    # The listen method is a blocking loop that waits for tasks.
    worker.listen()
