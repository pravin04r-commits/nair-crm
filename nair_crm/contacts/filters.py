"""
Filters for the contacts app.

This module defines filter classes used to search and filter contact records.
"""

# First party imports (Nair)
from nair.contrib.core.mixins import OwnerFiltersetMixin
from nair.contrib.generics.filters import NairFilterSet

# Local imports
from .models import Contact


class ContactFilter(OwnerFiltersetMixin, NairFilterSet):
    """
    Filter class for contact model
    """

    class Meta:
        """Filter options for the Contact model."""

        model = Contact
        fields = "__all__"
        exclude = ["additional_info"]
        search_fields = ["first_name", "last_name", "email"]
