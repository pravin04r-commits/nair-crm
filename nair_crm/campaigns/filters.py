"""
Defines filters for the Campaign model, enabling search and exclusion of specific fields.
"""

# First party imports (Nair)
from nair.contrib.core.mixins import OwnerFiltersetMixin
from nair.contrib.generics.filters import NairFilterSet

# Local imports
from .models import Campaign


class CampaignFilter(OwnerFiltersetMixin, NairFilterSet):
    """
    Campaign Filter
    """

    class Meta:
        """
        Meta class for CampaignFilter
        """

        model = Campaign
        fields = "__all__"
        exclude = ["additional_info"]
        search_fields = ["campaign_name"]
