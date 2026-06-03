# from celery_app import celery_app
# import smtplib 

# @celery_app.task
# def send_email_task(to: str, subject:str,body:str):
#        # This runs in the WORKER process, not FastAPI
#        print(f"Seding email to {to}...")
#        #call sendGrid/SES
#        return "done"


# #actual email bhejne ka kaam

#celery-beat wala part

from celery_app import celery


@celery.task(name="tasks.test_task")
def test_task():
    print("Task running 🚀")