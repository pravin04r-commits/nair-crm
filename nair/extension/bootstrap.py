"""
Bootstrap all Nair extension layers after Django has finished loading apps.

Called from ``nair.urls.project`` (after ``apps.ready``) so extension apps
listed after their target apps in ``INSTALLED_APPS`` are included.
"""

from __future__ import annotations

import logging

logger = logging.getLogger(__name__)


def bootstrap_extensions() -> None:
    """Compose form, filter, nav, list, card, kanban, and detail extensions once the app registry is fully ready."""
    try:
        from django.apps import apps as django_apps

        if not django_apps.ready:
            return
    except Exception:
        return

    try:
        from nair.extension.card.bootstrap import apply_card_extensions
        from nair.extension.detail.bootstrap import apply_detail_extensions
        from nair.extension.filter.bootstrap import apply_filter_extensions
        from nair.extension.forms.bootstrap import apply_form_extensions
        from nair.extension.kanban.bootstrap import apply_kanban_extensions
        from nair.extension.list.bootstrap import apply_list_extensions
        from nair.extension.nav.bootstrap import apply_nav_extensions

        apply_form_extensions(force=True)
        apply_filter_extensions(force=True)
        apply_nav_extensions(force=True)
        apply_list_extensions(force=True)
        apply_card_extensions(force=True)
        apply_kanban_extensions(force=True)
        apply_detail_extensions(force=True)
    except Exception as exc:
        logger.warning(
            "Nair extension bootstrap failed: %s",
            exc,
            exc_info=True,
        )
