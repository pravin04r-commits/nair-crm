"""App configuration for the activity module."""

# First party imports (Nair)
from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class ActivityConfig(AppLauncher):
    """
    Configuration class for the Activity app in Nair.
    """

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair.contrib.activity"
    label = "activity"
    verbose_name = _("Activity")

    url_prefix = "activity/"
    url_module = "nair.contrib.activity.urls"
    url_namespace = "activity"

    auto_import_modules = [
        "registration",
        "methods",
        "menu",
        "signals",
    ]

    celery_schedule_module = "celery_schedules"

    def get_api_paths(self):
        """
        Return API path configurations for this app.

        Returns:
            list: List of dictionaries containing path configuration
        """
        return [
            {
                "pattern": "/activity/",
                "view_or_include": "nair.contrib.activity.api.urls",
                "name": "activity_api",
                "namespace": "activity",
            }
        ]
