from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from celery.result import AsyncResult
from .tasks import create_celery_app
from pydantic import BaseModel

class JobRequest(BaseModel):
    number: int

app = FastAPI(title="Mini Distributed App")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

celery_app = create_celery_app()

@app.post("/start-job/")
def start_job(request: JobRequest):
    number = request.number
    task_ids = []
    for i in range(number):
        task = celery_app.send_task("app.tasks.square", args=[i])
        task_ids.append(task.id)
    return {"task_ids": task_ids}

@app.get("/job-status/{task_id}")
def job_status(task_id: str):
    result = AsyncResult(task_id, app=celery_app)
    return {
        "task_id": task_id,
        "status": result.status,
        "result": result.result,
    }