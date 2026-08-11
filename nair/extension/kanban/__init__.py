"""
Nair _inherit_kanban — compose NairKanbanView from extension apps.
"""

from nair.extension.kanban.bootstrap import apply_kanban_extensions
from nair.extension.kanban.debug import get_kanban_extensions, print_kanban_view_mro
from nair.extension.kanban.metaclass import KanbanExtension
from nair.extension.kanban.registry import (
    KANBAN_COMPOSED_MAP,
    KANBAN_EXTENSION_REGISTRY,
)
from nair.extension.kanban.resolve import (
    clear_kanban_extension_cache,
    get_resolved_kanban_view_path,
    resolve_kanban_view_class,
)

__all__ = [
    "KanbanExtension",
    "KANBAN_EXTENSION_REGISTRY",
    "KANBAN_COMPOSED_MAP",
    "apply_kanban_extensions",
    "resolve_kanban_view_class",
    "get_resolved_kanban_view_path",
    "clear_kanban_extension_cache",
    "get_kanban_extensions",
    "print_kanban_view_mro",
]
