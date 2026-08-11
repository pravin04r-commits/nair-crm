"""
AppConfig for the duplicates app
"""

# First party imports (Nair)
from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class DuplicatesConfig(AppLauncher):
    """App configuration class for duplicates."""

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair.contrib.duplicates"
    label = "duplicates"
    verbose_name = _("Clone Management")

    url_prefix = "duplicates/"
    url_module = "nair.contrib.duplicates.urls"

    auto_import_modules = ["menu", "registration", "inject"]
