"""
Feature registration for custom calendars.
"""

# First party imports (Nair)
from nair.registry.feature import register_feature

register_feature("custom_calendar", "custom_calendar_models", auto_register_all=False)
