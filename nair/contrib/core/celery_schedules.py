"""
Celery beat schedules for the Nair Core app.

Defines periodic tasks used by the core system,
such as processing scheduled exports.
"""

# Standard library imports
from datetime import timedelta

NAIR_BEAT_SCHEDULE = {
    "process-scheduled-exports": {
        "task": "nair.contrib.core.tasks.process_scheduled_exports",
        "schedule": timedelta(seconds=10),
    },
}
