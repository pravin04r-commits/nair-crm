"""
Shared constants for Nair generics forms.

Kept in a leaf module with no internal imports so both
nair.contrib.generics.forms and nair.contrib.core.forms.helpers
can import from here without creating a circular dependency.
"""

NAIR_FORM_EXCLUDE = [
    "company",
    "is_active",
    "created_at",
    "updated_at",
    "created_by",
    "updated_by",
    "additional_info",
]
