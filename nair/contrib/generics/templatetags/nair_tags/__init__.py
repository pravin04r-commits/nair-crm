"""
Template tags and filters for Nair templates.

This package provides Django template filters and helper functions used across
Nair templates. It is split into modules by concern; all tags are
registered on the single `register` so that {% load nair_tags %} continues
to work unchanged.
"""

from ._registry import register

# Import submodules so they register their filters/tags on `register`.
from . import (
    action_tags,
    asset_tags,
    datetime_filters,
    display_tags,
    field_filters,
    history_display,
    icon_tags,
    misc_tags,
    navigation_tags,
    permission_tags,
    url_filters,
)

__all__ = ["register"]
