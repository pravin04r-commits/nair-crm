"""
AppLauncher for the nair.contrib.theme app
"""

# First party imports (Nair)
from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class ThemeConfig(AppLauncher):
    """App configuration class for nair.contrib.theme."""

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair.contrib.theme"
    label = "theme"
    verbose_name = _("Theme Manager")

    auto_import_modules = [
        "menu",
        "signals",
        "registration",
    ]

    url_prefix = "theme/"
    url_module = "nair.contrib.theme.urls"
    url_namespace = "theme"
