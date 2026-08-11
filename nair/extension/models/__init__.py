"""
Nair _inherit_model extension system (_inherit_model on NairCoreModel).
"""

from nair.extension.models.autodetect import NairAutodetector
from nair.extension.models.metaclass import EXTENSION_REGISTRY, ExtensionModelBase
from nair.extension.models.migration_ops import (
    AlterInjectedField,
    InjectField,
    RemoveInjectedField,
)
from nair.extension.models.registry import INJECTION_MAP, lookup_injection_owner

__all__ = [
    "NairAutodetector",
    "ExtensionModelBase",
    "EXTENSION_REGISTRY",
    "INJECTION_MAP",
    "lookup_injection_owner",
    "InjectField",
    "AlterInjectedField",
    "RemoveInjectedField",
]
