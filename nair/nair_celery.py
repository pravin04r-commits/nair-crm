"""Celery application configuration for the Nair project."""

import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "nair.settings")

app = Celery("nair")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
