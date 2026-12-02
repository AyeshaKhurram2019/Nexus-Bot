import os
import time
from celery import Celery

# Get Redis URL from environment variables or default to local docker/redis service
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

# Initialize Celery application
celery_app = Celery(
    "nexus_worker",
    broker=REDIS_URL,
    backend=REDIS_URL
)

@celery_app.task(name="tasks.execute_heavy_job", bind=True)
def execute_heavy_job(self, task_name: str, payload: dict):
    """
    Simulates a heavy background task (like data scraping, AI model inference, 
    or webhook processing) asynchronously without blocking the API gateway.
    """
    print(f"[{self.request.id}] Starting task: {task_name}")
    
    # Simulate heavy workload processing time
    time.sleep(5)
    
    result = {
        "task_id": self.request.id,
        "task_name": task_name,
        "status": "completed",
        "processed_payload": payload,
        "timestamp": time.time()
    }
    
    print(f"[{self.request.id}] Task successfully finished!")
    return result
  
