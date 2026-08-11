"""App configuration for the contacts module."""

# First party imports (Nair)
from nair.apps import AppLauncher
from nair.utils.translation import gettext_lazy as _


class ContactsConfig(AppLauncher):
    """Contacts App Configuration"""

    default = True

    default_auto_field = "django.db.models.BigAutoField"
    name = "nair_crm.contacts"
    verbose_name = _("Contacts")

    url_prefix = "crm/contacts/"
    url_module = "nair_crm.contacts.urls"
    url_namespace = "contacts"

    auto_import_modules = [
        "registration",
        "signals",
        "menu",
        "dashboard",
    ]

    demo_data = {
        "files": [
            (11, "load_data/contact.json"),
        ],
        "order": 6,
    }

    def get_api_paths(self):
        """
        Return API path configurations for this app.

        Returns:
            list: List of dictionaries containing path configuration
        """
        return [
            {
                "pattern": "crm/contacts/",
                "view_or_include": "nair_crm.contacts.api.urls",
                "name": "nair_crm_contacts_api",
                "namespace": "nair_crm_contacts",
            }
        ]
