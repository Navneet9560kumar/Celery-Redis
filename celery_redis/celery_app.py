# import os
# from celery import Celery

# REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")

# celery_app = Celery(
#     "worker",
#     broker=REDIS_URL,
#     backend=REDIS_URL,
#     include=["tasks"]  # 👈 yeh line add karo
# )


#Celery ko Redis se connect kiya
# ye wala Celery wala hai 


# yaha se ham celery ka start karnge 

from celery import Celery
import os

REDIS_URL = os.getenv("REDIS_URL")# doker se utha raha hai  

celery = Celery(
    "worker",
    broker=REDIS_URL,
    backend=REDIS_URL,
)

celery.conf.imports = ("tasks",)

celery.conf.beat_schedule = {
    "print-every-10-seconds": {
        "task": "tasks.test_task",
        "schedule": 10.0,
            #  "schedule": crontab(hour=9, minute=0), ye line bhi func ke leye hai  ham use karte hai 
    }
}

celery.conf.timezone = "UTC"