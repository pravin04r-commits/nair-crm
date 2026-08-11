"""
Filters for the cadences app
"""

# First party imports (Nair)
from nair.contrib.core.mixins import OwnerFiltersetMixin
from nair.contrib.generics.filters import NairFilterSet

# Local imports
from .models import Cadence


class CadenceFilter(OwnerFiltersetMixin, NairFilterSet):
    """
    cadence filter
    """

    class Meta:
        """
        meta class for Review Process Filter
        """

        model = Cadence
        fields = "__all__"
        exclude = ["additional_info", "id", "review_fields"]
        search_fields = ["name", "module__model", "module__app_label"]
