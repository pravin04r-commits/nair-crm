"""
Filters for the forecast app.

This module defines filter classes used to search and filter forecast records.
"""

# First party imports (Nair)
from nair.contrib.generics.filters import NairFilterSet

# Local imports
from nair_crm.forecast.models import ForecastTarget, ForecastType


class ForecastTargetFilter(NairFilterSet):
    """
    Filter class for ForecastTarget model
    """

    class Meta:
        """Filter options for the ForecastTarget model."""

        model = ForecastTarget
        fields = "__all__"
        exclude = ["additional_info"]
        search_fields = ["target_amount"]


class ForecastTypeFilter(NairFilterSet):
    """
    Filter class for ForecastType model
    """

    class Meta:
        """Filter options for the ForecastType model."""

        model = ForecastType
        fields = "__all__"
        exclude = ["additional_info"]
        search_fields = ["name"]
