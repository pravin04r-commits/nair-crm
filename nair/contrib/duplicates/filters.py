"""
Filters for the duplicates app
"""

# Third-party imports (Django)
import django_filters

# First party imports (Nair)
from nair.contrib.core.models import NairContentType
from nair.contrib.generics.filters import NairFilterSet

# Local imports
from .models import DuplicateRule, MatchingRule


class MatchingRuleFilter(NairFilterSet):
    """
    Filter for MatchingRule
    """

    content_type = django_filters.ModelChoiceFilter(
        queryset=NairContentType.objects.all(),
        field_name="content_type",
    )

    class Meta:
        """Meta options for MatchingRuleFilter."""

        model = MatchingRule
        fields = ["content_type"]
        search_fields = ["name", "description"]


class DuplicateRuleFilter(NairFilterSet):
    """
    Filter for DuplicateRule
    """

    content_type = django_filters.ModelChoiceFilter(
        queryset=NairContentType.objects.all(),
        field_name="content_type",
    )
    matching_rule = django_filters.ModelChoiceFilter(
        queryset=MatchingRule.objects.all(),
        field_name="matching_rule",
    )

    class Meta:
        """Meta options for DuplicateRuleFilter."""

        model = DuplicateRule
        fields = ["content_type", "matching_rule"]
        search_fields = ["name", "description"]
