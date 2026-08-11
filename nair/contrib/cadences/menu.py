"""
This module registers Floating, Settings, My Settings, and Main Section menus
for the cadences app
"""

from nair.contrib.automations.menu import AutomationSettings

# First party imports (Nair)
from nair.urls import reverse_lazy
from nair.utils.translation import gettext_lazy as _

# Define your menu registration logic here

automation = AutomationSettings
automation.items.extend(
    [
        {
            "label": _("Cadences"),
            "url": reverse_lazy("cadences:cadence_view"),
            "hx-target": "#settings-content",
            "hx-push-url": "true",
            "hx-select": "#cadence-view",
            "hx-select-oob": "#settings-sidebar",
            "perm": "cadences.view_cadence",
            "order": 2,
        },
    ]
)
