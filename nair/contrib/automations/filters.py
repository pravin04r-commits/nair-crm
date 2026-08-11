"""
Filters for the automations app
"""

# First party imports (Nair)
from nair.contrib.generics.filters import NairFilterSet

# Local imports
from .models import NairAutomation

# Define your automations filters here


class NairAutomationFilter(NairFilterSet):
    """Filter set for NairMailConfiguration model."""

    class Meta:
        """Meta class for NairMailServerFilter."""

        model = NairAutomation
        fields = "__all__"
        exclude = ["additional_info"]
        search_fields = ["title"]
