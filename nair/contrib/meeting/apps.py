"""Configuration for the meeting integration app in Nair."""

from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class MeetingConfig(AppLauncher):
    """App configuration for the Nair Meeting Integration app."""

    default = True
    default_auto_field = "django.db.models.BigAutoField"
    name = "nair.contrib.meeting"
    label = "meeting"
    verbose_name = _("Meeting Integration")

    url_prefix = "meeting/"
    url_module = "nair.contrib.meeting.urls"
    url_namespace = "meeting"

    auto_import_modules = [
        "menu",
        "signals",
    ]
