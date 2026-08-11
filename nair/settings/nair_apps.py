"""Extension of INSTALLED_APPS with Nair modules."""

from nair.settings.base import INSTALLED_APPS

INSTALLED_APPS.extend(
    [
        "nair_crm.accounts",
        "nair_crm.contacts",
        "nair_crm.leads",
        "nair_crm.scoring_rules",
        "nair_crm.campaigns",
        "nair_crm.opportunities",
        "nair_crm.forecast",
        "booking",
        "calls",
    ]
)
