from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os

app = FastAPI(
    title="Nexus-Bot API Gateway",
    description="Asynchronous microservice orchestrator for managing tasks and webhooks.",
    version="1.0.0"
)

# Request schema for incoming tasks
class TaskRequest(BaseModel):
    task_name: str
    payload: dict

@app.get("/")
async def root():
    return {
        "status": "online",
        "service": "Nexus-Bot Gateway",
        "message": "Cloud microservice orchestrator is running successfully!"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "environment": os.getenv("ENVIRONMENT", "development")
    }

@app.post("/api/v1/trigger-task")
async def trigger_task(task: TaskRequest):
    try:
        # Placeholder for queuing the task into Celery / Redis
        job_id = "nexus_job_12345"
        return {
            "status": "success",
            "message": f"Task '{task.task_name}' successfully queued.",
            "job_id": job_id
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
      
