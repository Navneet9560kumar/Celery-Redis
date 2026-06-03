# Celery + FastAPI Task Queue

A simple task queue system built with FastAPI, Celery, and Redis. This setup lets you handle long-running jobs asynchronously without blocking your API requests.

## What This Does

- **FastAPI Server**: Handles incoming HTTP requests
- **Celery Workers**: Process tasks in the background
- **Celery Beat**: Schedules recurring tasks automatically
- **Redis**: Acts as the message broker connecting everything together

Great for sending emails, generating reports, processing videos, or anything that takes time without keeping users waiting.

## Tech Stack

- FastAPI (web framework)
- Celery (task queue)
- Redis (message broker)
- Docker & Docker Compose (containerization)
- Uvicorn (ASGI server)

## Getting Started

### Prerequisites

You need Docker and Docker Compose installed on your system.

### Setup & Run

1. **Clone or navigate to the project**
   ```bash
   cd celeryss
   ```

2. **Start everything with Docker Compose**
   ```bash
   docker-compose up
   ```

   This will start:
   - Redis on port `6380`
   - FastAPI server on port `8000`
   - Celery worker (processes tasks)
   - Celery Beat (handles scheduled tasks)

3. **Check if it's running**
   - Open http://localhost:8000 in your browser
   - FastAPI docs available at http://localhost:8000/docs

## Project Structure

```
celeryss/
├── docker-compose.yml          # Docker setup for all services
└── celery_redis/
    ├── main.py                 # FastAPI app code
    ├── tasks.py                # Celery tasks definition
    ├── celery_app.py           # Celery configuration
    ├── requirements.txt        # Python dependencies
    ├── Dockerfile              # Container build instructions
    └── celerybeat-schedule     # Celery Beat schedule database
```

## How It Works

### Basic Flow

1. User makes a request to FastAPI (e.g., `/send-email`)
2. FastAPI drops the job into Redis queue
3. Response returns immediately (doesn't wait for the job)
4. Celery worker picks up the job and processes it
5. User can check the task status using the task ID

### Example: Sending Emails

```python
# In tasks.py
@celery.task(name="tasks.send_email")
def send_email(to: str, subject: str, body: str):
    print(f"Sending email to {to}...")
    # Your email sending logic here
    return "done"

# In main.py (FastAPI)
@app.post("/send-email")
async def queue_email(to: str, subject: str, body: str):
    task = send_email.delay(to, subject, body)
    return {"status": "queued", "task_id": task.id}

# Check status anytime
@app.get("/task-status/{task_id}")
async def check_status(task_id: str):
    result = celery_app.AsyncResult(task_id)
    return {"status": result.status}
```

### Scheduled Tasks

Celery Beat lets you schedule tasks to run at specific times:

```python
# Task runs automatically on schedule
@celery.task(name="tasks.daily_cleanup")
def daily_cleanup():
    print("Running daily cleanup...")
```

## Configuration

### Redis Connection

The default Redis connection is:
```
redis://redis:6379/0
```

You can change this by editing the `REDIS_URL` environment variable in `docker-compose.yml`.

### Ports

- **FastAPI**: 8000 (http://localhost:8000)
- **Redis**: 6380 (accessible at redis:6379 inside Docker)

## Useful Commands

**View logs from all services:**
```bash
docker-compose logs -f
```

**View only worker logs:**
```bash
docker-compose logs -f celery_worker
```

**Restart services:**
```bash
docker-compose restart
```

**Stop everything:**
```bash
docker-compose down
```

**Rebuild images (after changing code):**
```bash
docker-compose up --build
```

## Common Use Cases

- **Email Sending**: Queue emails without blocking the response
- **Data Processing**: Handle large CSV imports in the background
- **Report Generation**: Create reports while users continue working
- **Image Processing**: Resize or convert images asynchronously
- **Notifications**: Send notifications at scheduled times

## Troubleshooting

**Tasks not processing?**
- Check if the worker is running: `docker-compose logs celery_worker`
- Verify Redis is accessible: `docker-compose logs redis`

**Redis connection issues?**
- Make sure port 6380 isn't already in use on your machine
- Check the REDIS_URL environment variable matches your setup

**Changes not showing up?**
- Rebuild the containers: `docker-compose up --build`

## Next Steps

- Define your tasks in `tasks.py`
- Create API endpoints in `main.py` that queue these tasks
- Set up scheduled tasks using Celery Beat
- Monitor task execution in the logs

## License

Feel free to use and modify this project as needed.
