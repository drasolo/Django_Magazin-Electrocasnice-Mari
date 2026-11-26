import schedule
import time
import django
import os
import sys
from magazin import tasks
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'electrocasnice.settings')
django.setup()

def run_scheduler():
    schedule.every(2).seconds.do(tasks.salut)
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    try:
        run_scheduler()
    except KeyboardInterrupt:
        print("Scheduler oprit manual.")
        sys.exit()
