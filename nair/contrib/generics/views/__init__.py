"""
Nair generics views package.

Aggregates generic list, detail, form, kanban, group-by, and helper views.
Import order is significant to avoid circular imports.
"""

from nair.contrib.generics.views.core import (
    NairView,
    NairTabView,
    NairHistorySectionView,
    NairDynamicCreateView,
)
from nair.contrib.generics.views.delete import NairSingleDeleteView
from nair.contrib.generics.views.details import (
    NairDetailView,
    NairModalDetailView,
    resolves_within_settings_shell,
)
from nair.contrib.generics.views.list import NairListView
from nair.contrib.generics.views.card import NairCardView
from nair.contrib.generics.views.split_view import NairSplitView
from nair.contrib.generics.views.detail_tabs import (
    NairDetailTabView,
    NairDetailSectionView,
)
from nair.contrib.generics.views.groupby import NairGroupByView
from nair.contrib.generics.views.chart import (
    ChartConfigJSONEncoder,
    NairChartView,
)
from nair.contrib.generics.views.kanban import NairKanbanView
from nair.contrib.generics.views.timeline import NairTimelineView
from nair.contrib.generics.views.attachments import (
    AttachmentListView,
    NairNotesAttachementSectionView,
    NairNotesAttachementDetailView,
    NairNotesAttachmentCreateView,
    NairNotesAttachmentDeleteView,
)
from nair.contrib.generics.views.global_search import GlobalSearchView
from nair.contrib.generics.views.related_list import (
    NairRelatedListSectionView,
    NairRelatedListContentView,
)
from nair.contrib.generics.views.single_form import NairSingleFormView
from nair.contrib.generics.views.multi_form import NairMultiStepFormView
from nair.contrib.generics.views.navbar import NairNavView

__all__ = [
    # Core Views
    "NairView",
    "NairTabView",
    "NairHistorySectionView",
    "NairDynamicCreateView",
    # Delete View
    "NairSingleDeleteView",
    # Detail Views
    "NairDetailView",
    "NairModalDetailView",
    # List View
    "NairListView",
    # Card View
    "NairCardView",
    # Split View
    "NairSplitView",
    # Detail Tabs
    "NairDetailTabView",
    "NairDetailSectionView",
    # GroupBy Views
    "NairGroupByView",
    # Chart Views
    "ChartConfigJSONEncoder",
    "NairChartView",
    # Kanban Views
    "NairKanbanView",
    # Timeline Views
    "NairTimelineView",
    # Attachment Views
    "AttachmentListView",
    "NairNotesAttachementSectionView",
    "NairNotesAttachementDetailView",
    "NairNotesAttachmentCreateView",
    "NairNotesAttachmentDeleteView",
    # Global Search
    "GlobalSearchView",
    # Related List
    "NairRelatedListSectionView",
    "NairRelatedListContentView",
    # Single Form View
    "NairSingleFormView",
    # Multi Form Views
    "NairMultiStepFormView",
    # Navbar View
    "NairNavView",
]
