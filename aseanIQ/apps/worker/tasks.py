from celery import Celery

celery = Celery(
    "tasks",
    broker="redis://redis:6379/0"
)


@celery.task
def process_article(article_text):
    print(article_text)
