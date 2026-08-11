"""
App configuration for the Nair utilities module.

This file defines the configuration class for the Nair utilities
application, specifying its metadata and settings.
"""

# First party imports (Nair)
from nair.apps import AppLauncher


class UtilsConfig(AppLauncher):
    """
    Configuration class for the Nair utilities application.

    This class specifies the default auto field type and the name of
    the application, which is used by Django to identify the app.
    """

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair.contrib.utils"
    label = "utils"
