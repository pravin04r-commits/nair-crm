"""Filter classes for notification template models."""

# First party imports (Nair)
from nair.contrib.generics.filters import NairFilterSet

# Local imports
from .models import NotificationTemplate

# Define your notifications filters here


class NotificationTemplateFilter(NairFilterSet):
    """Filter set for NairMailTemplate model."""

    class Meta:
        """Meta class for NairMailTemplateFilter."""

        model = NotificationTemplate
        fields = "__all__"
        exclude = ["additional_info"]
        search_fields = ["title"]
