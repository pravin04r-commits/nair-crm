"""
Feature registration for Accounts app.
"""

# First-party / Nair apps
from calls.registration import register_callable_model
from nair.contrib.cadences.registration import register_cadence_tab

# First-party / Nair apps
from nair.registry.feature import register_model_for_feature

register_model_for_feature(
    app_label="accounts",
    model_name="Account",
    all=True,
    features=[
        "duplicate_models",
        "approval_models",
        "reviews_models",
        "workflow_models",
        "scoring",
    ],
)

register_cadence_tab(
    app_label="accounts",
    model_name="Account",
    url_prefix="account-cadences-tab/<int:pk>/",
    url_name="account_cadences_tab",
)

register_callable_model("accounts", "Account", "account_number")
