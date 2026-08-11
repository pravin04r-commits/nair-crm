"""
URL patterns for nair_crm.forecast API
"""

# Third-party imports (other)
from rest_framework.routers import DefaultRouter

# First party imports (Nair)
from nair.urls import include, path

# Local imports
from nair_crm.forecast.api.views import (
    ForecastTargetUserViewSet,
    ForecastTargetViewSet,
    ForecastTypeViewSet,
    ForecastViewSet,
)

router = DefaultRouter()
router.register(r"forecast-types", ForecastTypeViewSet)
router.register(r"forecasts", ForecastViewSet)
router.register(r"forecast-targets", ForecastTargetViewSet)
router.register(r"forecast-target-users", ForecastTargetUserViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
