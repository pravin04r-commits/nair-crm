"""
Celery beat schedule configuration for mail app.

This module defines periodic tasks that are executed by Celery Beat,
including scheduled email processing tasks.
"""

# Standard library imports
from datetime import timedelta

NAIR_BEAT_SCHEDULE = {
    "process-scheduled-mails-every-minute": {
        "task": "nair.contrib.mail.tasks.process_scheduled_mails",
        "schedule": timedelta(seconds=10),
    },
}
