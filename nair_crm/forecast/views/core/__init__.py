"""
Forecast Views Module

This package provides forecast dashboard, type tab and opportunities views.
Submodules: dashboard, type_tab, opportunities.
"""

# Local imports
from nair_crm.forecast.views.core.dashboard import (
    ForecastNavbarView,
    ForecastTabView,
    ForecastView,
)
from nair_crm.forecast.views.core.opportunities import ForecastOpportunitiesView
from nair_crm.forecast.views.core.type_tab import (
    ForecastChartsModalView,
    ForecastTypeTabView,
)

__all__ = [
    "ForecastView",
    "ForecastNavbarView",
    "ForecastTabView",
    "ForecastTypeTabView",
    "ForecastChartsModalView",
    "ForecastOpportunitiesView",
]
