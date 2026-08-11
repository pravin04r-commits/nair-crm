"""Filters for ScoringRule model."""

from nair.contrib.generics.filters import NairFilterSet
from nair_crm.scoring_rules.models import ScoringRule


class ScoringRuleFilter(NairFilterSet):
    """Filter set for scoring rules."""

    class Meta:  # pylint: disable=missing-class-docstring
        model = ScoringRule
        fields = "__all__"
        exclude = ["additional_info"]
        search_fields = ["name"]
