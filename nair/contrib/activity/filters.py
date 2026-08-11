"""
filters module for Activity model to enable filtering based on various fields.
"""

# First party imports (Nair)
from nair.contrib.core.mixins import OwnerFiltersetMixin
from nair.contrib.generics.filters import NairFilterSet

# Local imports
from .models import Activity


class ActivityFilter(OwnerFiltersetMixin, NairFilterSet):
    """
    ActivityFilter class for filtering Activity model instances.
    """

    class Meta:
        """
        meta class for ActivityFilter
        """

        model = Activity
        fields = "__all__"
        exclude = ["additional_info", "id", "external_participants"]
        search_fields = ["subject", "activity_type"]
