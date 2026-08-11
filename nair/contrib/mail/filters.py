"""Filter classes for mail models."""

# First party imports (Nair)
from nair.contrib.generics.filters import NairFilterSet

# Local imports
from .models import NairMail, NairMailConfiguration, NairMailTemplate

# Define your mail filters here


class NairMailServerFilter(NairFilterSet):
    """Filter set for NairMailConfiguration model."""

    class Meta:
        """Meta class for NairMailServerFilter."""

        model = NairMailConfiguration
        fields = "__all__"
        exclude = ["additional_info", "token"]
        search_fields = ["host", "username"]


class NairMailTemplateFilter(NairFilterSet):
    """Filter set for NairMailTemplate model."""

    class Meta:
        """Meta class for NairMailTemplateFilter."""

        model = NairMailTemplate
        fields = "__all__"
        exclude = ["additional_info"]
        search_fields = ["title"]


class NairMailHistoryFilter(NairFilterSet):
    """Filter set for NairMail history list."""

    class Meta:
        """Meta class for NairMailHistoryFilter."""

        model = NairMail
        fields = "__all__"
        exclude = [
            "body",
            "rendered_body",
            "rendered_subject",
            "tracking_uid",
            "mail_status_message",
            "content_type",
            "object_id",
            "additional_info",
        ]
        search_fields = ["subject", "to"]
