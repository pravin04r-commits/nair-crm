"""App configuration for the `reviews` app."""

# First party imports (Nair)
from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class ReviewProcessConfig(AppLauncher):
    """Review Process app configuration."""

    default = True
    default_auto_field = "django.db.models.BigAutoField"

    name = "nair.contrib.process.reviews"
    label = "reviews"
    verbose_name = _("Review Process")

    # Mounted under this prefix by AppLauncher
    url_prefix = "review-process/"
    url_module = "nair.contrib.process.reviews.urls"
    url_namespace = "reviews"

    auto_import_modules = ["registration", "signals", "menu"]
