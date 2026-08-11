"""
Celery beat schedule for the workflow app.
"""

# Standard library imports
from datetime import timedelta

NAIR_BEAT_SCHEDULE = {
    "process-scheduled-workflow-executions": {
        "task": "nair.contrib.workflow.tasks.process_scheduled_workflow_executions",
        "schedule": timedelta(seconds=60),
    },
}
