"""Filter definitions for the `nair.contrib.reports` app."""

# First party imports (Nair)
from nair.contrib.generics.filters import NairFilterSet

# Local imports
from .models import Report  # Ensure your Report model is imported


class ReportFilter(NairFilterSet):
    """Filter set for filtering reports by various fields."""

    class Meta:
        """Meta options for ReportFilter."""

        model = Report
        fields = "__all__"
        exclude = ["additional_info"]
        search_fields = ["name"]
