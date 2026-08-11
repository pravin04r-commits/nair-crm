"""Leads app configuration."""

# First party imports (Nair)
from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class LeadsConfig(AppLauncher):
    """Leads App Configuration"""

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair_crm.leads"
    verbose_name = _("Leads")

    url_prefix = "crm/leads/"
    url_module = "nair_crm.leads.urls"
    url_namespace = "leads"

    auto_import_modules = [
        "registration",
        "signals",
        "menu",
        "dashboard",
    ]

    celery_schedule_module = "celery_schedules"
    celery_schedule_variable = "NAIR_CRM_BEAT_SCHEDULE"

    demo_data = {
        "files": [
            (4, "load_data/lead_stage.json"),
            (5, "load_data/leads.json"),
        ],
        "order": 2,
    }

    report_files = [
        "report_data/reports.json",
    ]

    def get_api_paths(self):
        """
        Return API path configurations for this app.

        Returns:
            list: List of dictionaries containing path configuration
        """
        return [
            {
                "pattern": "crm/leads/",
                "view_or_include": "nair_crm.leads.api.urls",
                "name": "nair_crm_leads_api",
                "namespace": "nair_crm_leads",
            }
        ]
