"""
App configuration for the booking app.
"""

from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class BookingConfig(AppLauncher):
    """
    Configuration class for the booking app in Nair.
    """

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "booking"
    verbose_name = _("Booking")

    url_prefix = "booking/"
    url_module = "booking.urls"
    url_namespace = "booking"

    auto_import_modules = [
        "registration",
        "signals",
        "menu",
    ]

    celery_schedule_module = "celery_schedules"
    celery_schedule_variable = "NAIR_BEAT_SCHEDULE"
