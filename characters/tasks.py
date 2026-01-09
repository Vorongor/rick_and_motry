from characters.models import Character

from celery import shared_task, Celery

from characters.scraper import sync_characters_with_api


@shared_task
def sync_with_api() -> None:
    sync_characters_with_api()