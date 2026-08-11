"""
This module registers Floating, Settings, My Settings, and Main Section menus
for the theme app
"""

from nair.menu import settings_menu

# First party imports (Nair)
from nair.urls import reverse_lazy
from nair.utils.translation import gettext_lazy as _

# Local imports
from .apps import ThemeConfig
from .models import NairColorTheme

# Define your menu registration logic here


@settings_menu.register
class ThemeSettings:
    """Settings menu for Theme settings module"""

    title = ThemeConfig.verbose_name
    icon = "/theme/assets/icons/theme.svg"
    order = 7
    items = [
        {
            "label": NairColorTheme()._meta.verbose_name,
            "url": reverse_lazy("theme:color_theme_view"),
            "hx-push-url": "true",
            "hx-target": "#settings-content",
            "hx-select": "#theme-view",
            "hx-select-oob": "#settings-sidebar",
            "perm": "theme.view_naircolortheme",
        },
    ]
