"""
Nair generics forms package.

Re-exports form classes and widgets from submodules so callers can use:
from nair.contrib.generics.forms import NairModelForm, KanbanGroupByForm
"""

from nair.contrib.generics.forms.constants import NAIR_FORM_EXCLUDE

from nair.contrib.generics.forms.generics import (
    KanbanGroupByForm,
    TimelineSpanByForm,
    ColumnSelectionForm,
    SaveFilterListForm,
    PasswordInputWithEye,
    NairHistoryForm,
    RowFieldWidget,
    RowField,
    CustomFileInput,
    NairAttachmentForm,
    PhoneWidget,
    PhoneField,
    CheckboxGridSelectMultiple,
)
from nair.contrib.generics.forms.multi_step import NairMultiStepForm
from nair.contrib.generics.forms.single_step import NairModelForm

__all__ = [
    # Base Forms
    "KanbanGroupByForm",
    "TimelineSpanByForm",
    "ColumnSelectionForm",
    "SaveFilterListForm",
    "PasswordInputWithEye",
    "NairHistoryForm",
    "RowFieldWidget",
    "RowField",
    "CustomFileInput",
    "NairAttachmentForm",
    "CheckboxGridSelectMultiple",
    # Phone widgets
    "PhoneWidget",
    "PhoneField",
    # Multi-step Forms
    "NairMultiStepForm",
    # Single-step Forms
    "NairModelForm",
    # Shared exclude list
    "NAIR_FORM_EXCLUDE",
]
