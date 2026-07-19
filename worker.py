import json
import redis

from app.config import settings

QUEUE_NAME = "notification_queue"

redis_client = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    decode_responses=True,
    socket_timeout=None,
)

print("Worker started...")

while True:

    _, raw = redis_client.blpop(QUEUE_NAME)

    job = json.loads(raw)

    if job["type"] == "event_updated":

        print(
            f"[Notification] Customers notified for event {job['eventId']}"
        )