"""
This module registers Floating, Settings, My Settings, and Main Section menus
for the Nair platform Notifications app
"""

from nair.menu import settings_menu

# First party imports (Nair)
from nair.urls import reverse_lazy
from nair.utils.translation import gettext_lazy as _

# Local imports
from .models import NotificationTemplate


@settings_menu.register
class NotificationSettings:
    """Settings menu for Notification module"""

    title = _("Notifications")
    icon = "/assets/icons/notification.svg"
    order = 4
    items = [
        {
            "label": NotificationTemplate()._meta.verbose_name,
            "url": reverse_lazy("notifications:notification_template_view"),
            "hx-target": "#settings-content",
            "hx-push-url": "true",
            "hx-select": "#notification-template-view",
            "hx-select-oob": "#settings-sidebar",
            "perm": "notifications.view_notificationtemplate",
        },
    ]
