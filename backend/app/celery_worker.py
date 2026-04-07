from .tasks import celery_app

# Worker will run using: celery -A app.celery_worker.celery_app worker --loglevel=info 