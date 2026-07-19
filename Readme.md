# Event Booking System

A backend Event Booking System built using **FastAPI**, **MongoDB**, and **Redis**. The application supports authentication, role-based access control, event management, ticket booking, and asynchronous background processing.

---

## Tech Stack

- FastAPI
- MongoDB
- Redis
- JWT Authentication
- Motor (Async MongoDB Driver)
- Pydantic
- Python 3.12

---

## Features

### Authentication

- User Signup
- User Login
- JWT Authentication
- Role-Based Authorization

Supported Roles:

- Organizer
- Customer

---

### Event Management

Organizers can:

- Create events
- Update their own events
- View events

Customers can:

- View all events
- View individual event details

---

### Booking System

Customers can:

- Book tickets for an event
- Automatically reduce available tickets
- Prevent overbooking using an atomic MongoDB update

---

### Background Worker

The application uses Redis as a message queue.

Background jobs include:

- Booking confirmation
- Event update notifications

The worker consumes jobs independently from the API, simulating asynchronous email and notification delivery.

---

## Project Structure

```
app/
│
├── auth/
│   ├── dependencies.py
│   ├── jwt.py
│   └── password.py
│
├── routes/
│   ├── auth.py
│   ├── event.py
│   └── booking.py
│
├── schemas/
│   ├── auth.py
│   ├── event.py
│   └── booking.py
│
├── services/
│   ├── auth_service.py
│   ├── booking_service.py
│   ├── event_service.py
│   └── queue_service.py
│
├── utils/
│   └── helper.py
│
├── database.py
├── config.py
└── main.py

worker.py
requirements.txt
README.md
```

---

## Setup Instructions

### Clone Repository

```bash
git clone <repository-url>
cd event-booking-system
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Configure Environment Variables

Create a `.env` file.

```env
MONGO_URI=mongodb://localhost:27017
DATABASE_NAME=event_booking

REDIS_HOST=localhost
REDIS_PORT=6379

SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

## Run the API

```bash
uvicorn app.main:app --reload
```

Swagger Documentation

```
http://localhost:8000/docs
```

---

## Run the Worker

Open another terminal.

```bash
python worker.py
```

---

## API Endpoints

### Authentication

| Method | Endpoint | Access |
|---------|----------|--------|
| POST | /auth/signup | Public |
| POST | /auth/login | Public |

---

### Events

| Method | Endpoint | Access |
|---------|----------|--------|
| POST | /events | Organizer |
| GET | /events | Public |
| GET | /events/{id} | Public |
| PUT | /events/{id} | Organizer |

---

### Bookings

| Method | Endpoint | Access |
|---------|----------|--------|
| POST | /events/{id}/book | Customer |

---

## Booking Flow

1. Customer logs in.
2. Customer books tickets.
3. System validates ticket availability.
4. Tickets are atomically reserved.
5. Booking is stored in MongoDB.
6. Booking confirmation job is pushed to Redis.
7. Worker processes the job asynchronously.

---

## Event Update Flow

1. Organizer updates an event.
2. Event is updated in MongoDB.
3. Notification job is pushed to Redis.
4. Worker processes the notification asynchronously.

---

## Assumptions

- Users register either as an Organizer or a Customer.
- Authentication is handled using JWT.
- One booking belongs to one customer.
- Ticket booking decreases available tickets atomically.
- Background notifications are simulated using a Redis worker.

---

## Future Improvements

- Booking cancellation
- Event deletion
- Email integration
- Pagination and filtering
- Refresh tokens
- Docker Compose deployment
- Unit and integration tests

---

## Author

**Srishti Bhatt**