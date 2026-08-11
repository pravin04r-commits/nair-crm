"""
This module registers Floating, Settings, My Settings, and Main Section menus
for the workflow app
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
            "label": _("Workflow Rules"),
            "url": reverse_lazy("workflow:workflow_rule_view"),
            "hx-target": "#settings-content",
            "hx-push-url": "true",
            "hx-select": "#workflow-rule-view",
            "hx-select-oob": "#settings-sidebar",
            "perm": "workflow.view_workflowrule",
            "order": 3,
        },
    ]
)
