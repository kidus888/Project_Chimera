import redis
import json
from abc import ABC, abstractmethod
from .models import TaskInput
from .orchestrator import get_redis_connection, TASK_CHANNEL

class Worker(ABC):
    """
    Abstract Base Class for a Worker agent that listens to the Redis task channel
    and processes tasks.
    """
    def __init__(self):
        self.redis_conn = get_redis_connection()
        self.pubsub = self.redis_conn.pubsub()
        self.pubsub.subscribe(TASK_CHANNEL)
        print(f"Worker subscribing to channel '{TASK_CHANNEL}'...")

    @abstractmethod
    def handle_task(self, task: TaskInput):
        """
        The core logic for processing a task. This must be implemented by
        a concrete worker subclass.
        
        Args:
            task (TaskInput): The task to be processed.
        """
        pass

    def listen(self):
        """
        Listens for messages on the subscribed Redis channel and processes them.
        This is a blocking loop.
        """
        for message in self.pubsub.listen():
            if message['type'] == 'message':
                try:
                    task_data = json.loads(message['data'])
                    task = TaskInput(**task_data)
                    print(f"Worker received task: {task.task_id}")
                    self.handle_task(task)
                except (json.JSONDecodeError, TypeError) as e:
                    print(f"Error decoding task: {e}")
