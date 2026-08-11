"""App configuration for the opportunities module."""

# First party imports (Nair)
from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class OpportunitiesConfig(AppLauncher):
    """Opportunities App Configuration"""

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair_crm.opportunities"
    verbose_name = _("Opportunities")

    url_prefix = "crm/opportunities/"
    url_module = "nair_crm.opportunities.urls"
    url_namespace = "opportunities"

    auto_import_modules = [
        "registration",
        "signals",
        "menu",
        "dashboard",
    ]

    demo_data = {
        "files": [
            (8, "load_data/opportunity_stage.json"),
            (9, "load_data/opportunity.json"),
        ],
        "order": 3,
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
                "pattern": "crm/opportunities/",
                "view_or_include": "nair_crm.opportunities.api.urls",
                "name": "nair_crm_opportunities_api",
                "namespace": "nair_crm_opportunities",
            }
        ]
