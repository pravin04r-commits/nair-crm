"""
App configuration for the cadences app.
"""

# First party imports (Nair)
from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class CadencesConfig(AppLauncher):
    """
    Configuration class for the cadences app in Nair.
    """

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair.contrib.cadences"
    label = "cadences"
    verbose_name = _("Cadences")

    url_prefix = "cadences/"
    url_module = "nair.contrib.cadences.urls"
    url_namespace = "cadences"

    auto_import_modules = [
        "registration",
        "signals",
        "menu",
        "inject",
    ]
