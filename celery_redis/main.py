# from fastapi import FastAPI
# from tasks import send_email_task
# from datetime import datetime
# import pytz

# app = FastAPI()

# @app.post("/send-email")
# async def send_email(to: str,subject:str, body: str):
#       # task = send_email_task.delay(to, subject,body)  # drops in Redis, returns instantly

#       task = send_email_task.apply_async(
#             args=[to,subject,body],
#             countdown=30,
#             retry=True,
#             max_retries=3,
#       )
#       return {"status":"queued","task_id":task.id}


# @app.post("/send-email")
# async def send_email(to: str, subject: str, body: str, hour: int, minute: int, am_pm: str):
    
#     if am_pm.upper() == "PM" and hour != 12:
#         hour = hour + 12
#     elif am_pm.upper() == "AM" and hour == 12:
#         hour = 0
    
#     ist = pytz.timezone("Asia/Kolkata")
#     now = datetime.now(ist)
#     send_time = now.replace(hour=hour, minute=minute, second=0, microsecond=0)  #  minute add kiya
    
#     task = send_email_task.apply_async(
#         args=[to, subject, body],
#         eta=send_time
#     )
    
#     return {
#         "status": "scheduled",
#         "task_id": task.id,
#         "will_send_at": str(send_time)
#     }


# @app.get("/task-status/{task_id}")
# async def get_status(task_id:str):
#       from celery_app import celery_app
#       result = celery_app.AsyncResult(task_id)
#       return {"status": result.status}


#FastAPI routes — email queue mein daalo, status check karo

#ab celery dict
from fastapi import FastAPI
from tasks import test_task

app = FastAPI()

@app.get("/")
def home():
      return {"message": "FastAPI + Celery chal raha hai "}


@app.get("/send-task")
def send_task():
       # Celery task queue me bhej diya
       test_task.delay()

       return {
              "status":"task sent to celery worker"
       }