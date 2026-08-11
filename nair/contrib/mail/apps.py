"""Django app configuration for the Nair mail system."""

# First party imports (Nair)
from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class MailConfig(AppLauncher):
    """App configuration class for the Nair mail system."""

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair.contrib.mail"
    label = "mail"
    verbose_name = _("Mail System")

    template_files = [
        "load_template/template.json",
    ]

    url_prefix = "mail/"
    url_module = "nair.contrib.mail.urls"
    url_namespace = "mail"

    auto_import_modules = [
        "registration",
        "signals",
        "scheduler",
        "menu",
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
                "pattern": "mail/",
                "view_or_include": "nair.contrib.mail.api.urls",
                "name": "mail_api",
                "namespace": "mail",
            }
        ]
