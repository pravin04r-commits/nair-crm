"""
Views for Nair Mail app.

This package provides mail form, recipients, preview, draft, delete and schedule views.
Submodules: base, form, recipients, preview_draft, delete_schedule.
"""

from nair.contrib.mail.views.core.base import (
    extract_inline_images_with_cid,
    parse_email_pills_context,
)
from nair.contrib.mail.views.core.schedule import (
    NairMailtDeleteView,
    ScheduleMailModallView,
    ScheduleMailView,
)
from nair.contrib.mail.views.core.form import NairMailFormView
from nair.contrib.mail.views.core.preview_draft import (
    CheckDraftChangesView,
    DiscardDraftView,
    NairMailPreviewView,
    SaveDraftView,
)
from nair.contrib.mail.views.core.recipients import (
    AddEmailView,
    EmailSuggestionView,
    NairMailFieldSelectionView,
    RemoveEmailView,
)
from nair.contrib.mail.views.core.track import TrackOpenView

__all__ = [
    "parse_email_pills_context",
    "extract_inline_images_with_cid",
    "NairMailFormView",
    "AddEmailView",
    "RemoveEmailView",
    "EmailSuggestionView",
    "NairMailFieldSelectionView",
    "NairMailPreviewView",
    "CheckDraftChangesView",
    "SaveDraftView",
    "DiscardDraftView",
    "NairMailtDeleteView",
    "ScheduleMailView",
    "ScheduleMailModallView",
    "TrackOpenView",
]
