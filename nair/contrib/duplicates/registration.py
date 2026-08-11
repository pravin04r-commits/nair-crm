"""
Feature registration for Nair duplicates app.
"""

# First party imports (Nair)
from nair.registry.feature import register_feature

register_feature(
    "duplicate_data",
    "duplicate_models",
    auto_register_all=False,
)
