"""
Menu registration for the Nair CRM Scoring Rules app.
"""

from nair.contrib.core.menu import BaseSettings
from nair.urls import reverse_lazy
from nair_crm.scoring_rules.models import ScoringRule

BaseSettings.items.append(
    {
        "label": ScoringRule()._meta.verbose_name,
        "url": reverse_lazy("scoring_rules:scoring_rule_view"),
        "hx-target": "#settings-content",
        "hx-push-url": "true",
        "hx-select": "#scoring-rule-view",
        "hx-select-oob": "#settings-sidebar",
        "perm": "scoring_rules.view_scoringrule",
    },
)
