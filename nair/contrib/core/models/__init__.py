"""
Nair core models package.

Exposes base models (Company, NairContentType, NairCoreModel, etc.),
organization (Department, Role, TeamRole, ...), activity, attachments,
filters, business hours, finance, import/export, recycle bin, system,
user, and visibility models for use across the application.
"""

from nair.contrib.core.models.base import (
    Company,
    NairContentType,
    CompanyFilteredManager,
    NairCoreModel,
)
from nair.contrib.core.models.organization import (
    Department,
    Role,
    TeamRole,
    CustomerRole,
    PartnerRole,
)
from nair.contrib.core.models.activity import (
    RecentlyViewedManager,
    RecentlyViewed,
)
from nair.contrib.core.models.attachments import NairAttachment
from nair.contrib.core.models.filters import (
    KanbanGroupBy,
    TimelineSpanBy,
    SavedFilterList,
    PinnedView,
    QuickFilter,
)
from nair.contrib.core.models.business_hours import (
    BusinessHourDayMixin,
    BusinessHour,
    ShiftHour,
)
from nair.contrib.core.models.holidays import Holiday
from nair.contrib.core.models.finance import (
    MultipleCurrency,
    DatedConversionRate,
    FiscalYear,
    FiscalYearInstance,
    Quarter,
    Period,
)
from nair.contrib.core.models.import_export import (
    NairImport,
    ImportHistory,
    NairExport,
    ExportSchedule,
)
from nair.contrib.core.models.recyclebin import (
    RecycleBin,
    RecycleBinPolicy,
)
from nair.contrib.core.models.system import (
    NairSettings,
    NairAboutSystem,
    ActiveTab,
)
from nair.contrib.core.models.user import (
    NairUser,
    NairSwitchCompany,
    NairUserProfile,
    FieldPermission,
)
from nair.contrib.core.models.visibility import (
    ListColumnVisibility,
    DetailFieldVisibility,
)

__all__ = [
    "Company",
    "NairContentType",
    "CompanyFilteredManager",
    "NairCoreModel",
    "Department",
    "Role",
    "TeamRole",
    "CustomerRole",
    "PartnerRole",
    "RecentlyViewedManager",
    "RecentlyViewed",
    "NairAttachment",
    "KanbanGroupBy",
    "TimelineSpanBy",
    "SavedFilterList",
    "PinnedView",
    "QuickFilter",
    "BusinessHourDayMixin",
    "BusinessHour",
    "ShiftHour",
    "Holiday",
    "MultipleCurrency",
    "DatedConversionRate",
    "FiscalYear",
    "FiscalYearInstance",
    "Quarter",
    "Period",
    "NairImport",
    "ImportHistory",
    "NairExport",
    "ExportSchedule",
    "RecycleBin",
    "RecycleBinPolicy",
    "NairSettings",
    "NairAboutSystem",
    "ActiveTab",
    "NairUser",
    "NairSwitchCompany",
    "NairUserProfile",
    "FieldPermission",
    "ListColumnVisibility",
    "DetailFieldVisibility",
]
