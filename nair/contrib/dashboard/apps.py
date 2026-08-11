"""App configuration for dashboard app."""

# First party imports (Nair)
from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class DashboardConfig(AppLauncher):
    """
    NairDashboardConfig App Configuration
    """

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair.contrib.dashboard"
    label = "dashboard"
    verbose_name = _("Dashboard")

    url_prefix = "dashboard/"
    url_module = "nair.contrib.dashboard.urls"
    url_namespace = "dashboard"

    auto_import_modules = [
        "registration",
        "signals",
        "menu",
    ]

    # Define API paths for this app
    def get_api_paths(self):
        """
        Return API path configurations for this app.

        Returns:
            list: List of dictionaries containing path configuration
        """
        return [
            {
                "pattern": "/dashboard/",
                "view_or_include": "nair.contrib.dashboard.api.urls",
                "name": "dashboard_api",
                "namespace": "dashboard",
            }
        ]
