"""
Feature registration for the nair_booking app.
"""

# First party imports (Nair)
from nair.registry.feature import register_model_for_feature

register_model_for_feature(
    app_label="booking",
    model_name="Booking",
    features=["export_data"],
)
