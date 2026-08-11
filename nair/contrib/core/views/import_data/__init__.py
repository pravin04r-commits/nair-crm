"""
Data import functionality for Nair.

This package provides views and utilities for importing data from CSV and Excel
files into Nair models. Submodules:
"""

# First party imports (Nair)
from nair.contrib.core.views.import_data.aux_views import (
    DownloadErrorFileView,
    DownloadImportedFileView,
    DownloadTemplateModalView,
    DownloadTemplateView,
    GetModelFieldsView,
    GetUniqueValuesView,
    ImportHistoryView,
    UpdateFieldStatusView,
    UpdateValueMappingStatusView,
)
from nair.contrib.core.views.import_data.base import (
    IMPORT_EXCLUDED_FIELDS,
    ImportDataView,
    ImportTabView,
    ImportView,
    get_model_verbose_name,
)
from nair.contrib.core.views.import_data.step1 import ImportStep1View
from nair.contrib.core.views.import_data.step2 import ImportStep2View
from nair.contrib.core.views.import_data.step3 import ImportStep3View
from nair.contrib.core.views.import_data.step4 import ImportStep4View

__all__ = [
    "IMPORT_EXCLUDED_FIELDS",
    "ImportView",
    "ImportTabView",
    "ImportDataView",
    "ImportStep1View",
    "ImportStep2View",
    "ImportStep3View",
    "ImportStep4View",
    "GetModelFieldsView",
    "UpdateFieldStatusView",
    "GetUniqueValuesView",
    "UpdateValueMappingStatusView",
    "DownloadErrorFileView",
    "ImportHistoryView",
    "DownloadImportedFileView",
    "DownloadTemplateModalView",
    "DownloadTemplateView",
    "get_model_verbose_name",
]
