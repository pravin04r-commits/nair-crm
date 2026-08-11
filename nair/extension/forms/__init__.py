"""
Nair _inherit_form — compose concrete target forms from extension apps.
"""

from nair.extension.forms.bootstrap import apply_form_extensions
from nair.extension.forms.debug import get_form_extensions, print_form_mro
from nair.extension.forms.metaclass import FormExtension
from nair.extension.forms.registry import FORM_COMPOSED_MAP, FORM_EXTENSION_REGISTRY
from nair.extension.forms.resolve import (
    clear_form_extension_cache,
    resolve_form_class,
)

__all__ = [
    "FormExtension",
    "FORM_EXTENSION_REGISTRY",
    "FORM_COMPOSED_MAP",
    "apply_form_extensions",
    "resolve_form_class",
    "clear_form_extension_cache",
    "get_form_extensions",
    "print_form_mro",
]
