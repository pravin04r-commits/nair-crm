"""
App configuration for the approvals app.
"""

# First party imports (Nair)
from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class ApprovalsConfig(AppLauncher):
    """
    Configuration class for the approvals app in Nair.
    """

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair.contrib.process.approvals"
    label = "approvals"
    verbose_name = _("Approvals")

    url_prefix = "approvals/"
    url_module = "nair.contrib.process.approvals.urls"
    url_namespace = "approvals"

    auto_import_modules = [
        "registration",
        "signals",
        "menu",
    ]
