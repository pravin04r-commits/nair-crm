"""
Nair generics app configuration.

This module defines the AppLauncher for the nair.contrib.generics application and performs
application startup tasks such as URL registration and signal imports.
"""

# First party imports (Nair)
from nair.apps import AppLauncher


class GenericsConfig(AppLauncher):
    """App configuration for nair.contrib.generics application."""

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair.contrib.generics"
    label = "generics"

    url_prefix = "generics/"
    url_module = "nair.contrib.generics.urls"
    url_namespace = "generics"

    auto_import_modules = ["signals"]
