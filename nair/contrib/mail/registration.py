"""
Feature registration for Nair Mail app.
"""

# First party imports (Nair)
from nair.registry.feature import register_feature, register_model_for_feature

register_feature("mail_template", "mail_template_models")

register_model_for_feature(
    app_label="mail",
    model_name="NairMail",
    features=["export_data"],
)
