"""Filters for nair.contrib.dashboard app."""

# First party imports (Nair)
from nair.contrib.generics.filters import NairFilterSet

# Local imports
from .models import Dashboard


class DashboardFilter(NairFilterSet):
    """Dashboard Filter"""

    class Meta:
        """Meta class for DashboardFilter"""

        model = Dashboard
        fields = "__all__"
        exclude = ["additional_info"]
        search_fields = ["name"]
