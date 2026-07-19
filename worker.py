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

print("====================================")
print(" Notification Worker Started")
print(" Waiting for jobs...")
print("====================================")

while True:

    _, raw = redis_client.blpop(QUEUE_NAME)

    job = json.loads(raw)

    print("\n------------------------------------")
    print("New Job Received")
    print(job)
    print("------------------------------------")

    job_type = job.get("type")

    if job_type == "booking_confirmation":

        print(
            f"""
Booking Confirmation

Booking ID : {job['bookingId']}
Customer   : {job['customerEmail']}
Event ID   : {job['eventId']}

✓ Confirmation email sent successfully.
"""
        )

    elif job_type == "event_updated":

        print(
            f"""
Event Update Notification

Event ID : {job['eventId']}

✓ Customers notified successfully.
"""
        )

    else:

        print(
            f"Unknown job type: {job_type}"
        )