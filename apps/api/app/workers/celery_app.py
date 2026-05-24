from celery import Celery
app = Celery('mimir', broker='redis://redis:6379/0', backend='redis://redis:6379/0')

@app.task
def ping():
    return 'pong'
