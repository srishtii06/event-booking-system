import json
import redis

from app.config import settings

QUEUE_NAME = "notification_queue"

redis_client = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    decode_responses=True,
)


def enqueue(job: dict):
    redis_client.rpush(
        QUEUE_NAME,
        json.dumps(job)
    )