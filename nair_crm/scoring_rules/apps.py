"""
App configuration for the scoring_rules app.
"""

from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class ScoringRulesConfig(AppLauncher):
    """
    Configuration class for the scoring_rules app in Nair.
    """

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair_crm.scoring_rules"
    verbose_name = _("Scoring Rules")

    url_prefix = "crm/scoring/"
    url_module = "nair_crm.scoring_rules.urls"
    url_namespace = "scoring_rules"

    auto_import_modules = [
        "registration",
        "signals",
        "menu",
    ]

    def get_api_paths(self):
        """Return API path configurations for this app."""
        return [
            {
                "pattern": "crm/scoring/",
                "view_or_include": "nair_crm.scoring_rules.api.urls",
                "name": "nair_crm_scoring_rules_api",
                "namespace": "nair_crm_scoring_rules",
            }
        ]
