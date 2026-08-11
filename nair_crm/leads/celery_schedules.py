"""Celery beat schedules for CRM leads module."""

# Third-party imports (other)
from celery.schedules import crontab

NAIR_CRM_BEAT_SCHEDULE = {
    "fetch-emails-every-minute": {
        "task": "nair_crm.leads.tasks.fetch_emails_to_leads",  # Fixed path
        "schedule": crontab(minute="*"),  # Every minute
    },
}
