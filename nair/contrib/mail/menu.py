"""
This module registers Floating, Settings, My Settings, and Main Section menus
for the Nair Core app.
"""

from nair.menu import settings_menu

# First party imports (Nair)
from nair.urls import reverse_lazy
from nair.utils.translation import gettext_lazy as _


@settings_menu.register
class MailSettings:
    """Settings menu entries for the Mail module."""

    title = _("Mail")
    icon = "/assets/icons/email-orange.svg"
    order = 3
    items = [
        {
            "label": _("Outgoing Mail Server"),
            "url": reverse_lazy("mail:mail_server_view"),
            "hx-target": "#settings-content",
            "hx-push-url": "true",
            "hx-select": "#mail-server-view",
            "hx-select-oob": "#settings-sidebar",
            "perm": "mail.view_nairmailconfiguration",
        },
        {
            "label": _("Incoming Mail Server"),
            "url": reverse_lazy("mail:incoming_mail_server_view"),
            "hx-target": "#settings-content",
            "hx-push-url": "true",
            "hx-select": "#mail-server-view",
            "hx-select-oob": "#settings-sidebar",
            "perm": "mail.view_nairmailconfiguration",
        },
        {
            "label": _("Mail Template"),
            "url": reverse_lazy("mail:mail_template_view"),
            "hx-target": "#settings-content",
            "hx-push-url": "true",
            "hx-select": "#mail-template-view",
            "hx-select-oob": "#settings-sidebar",
            "perm": "mail.view_nairmailtemplate",
        },
        {
            "label": _("Mail History"),
            "url": reverse_lazy("mail:mail_history_view"),
            "hx-target": "#settings-content",
            "hx-push-url": "true",
            "hx-select": "#mail-history-view",
            "hx-select-oob": "#settings-sidebar",
            "perm": "mail.view_nairmail",
        },
    ]
