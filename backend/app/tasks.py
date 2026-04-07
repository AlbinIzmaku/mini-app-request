from celery import Celery
import time

def create_celery_app():
    celery = Celery(
        "tasks",
        broker="redis://redis:6379/0",
        backend="redis://redis:6379/0",
    )
    return celery

celery_app = create_celery_app()

@celery_app.task(name="app.tasks.square")
def square(x):
    time.sleep(2)  # simulate heavy work
    return x * x