import redis
import os
from dotenv import load_dotenv
from .models import TaskInput

load_dotenv()

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
TASK_CHANNEL = "chimera_tasks"

def get_redis_connection():
    """Establishes a connection to Redis."""
    return redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0, decode_responses=True)

def publish_task(task: TaskInput, redis_conn=None):
    """
    Serializes a TaskInput object and publishes it to the Redis TASK_CHANNEL.
    
    Args:
        task (TaskInput): The task to be published.
        redis_conn: An optional existing Redis connection.
    """
    if redis_conn is None:
        redis_conn = get_redis_connection()
        
    task_json = task.model_dump_json()
    redis_conn.publish(TASK_CHANNEL, task_json)
    print(f"Published task {task.task_id} to channel '{TASK_CHANNEL}'.")
