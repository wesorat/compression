from celery import Celery
from backend.common.config import settings

celery_app = Celery(
    "sender",
    broker=settings.REDIS_URL,
)
