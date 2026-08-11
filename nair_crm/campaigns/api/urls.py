"""
URL patterns for nair_crm.campaigns API
"""

# Third-party imports (other)
from rest_framework.routers import DefaultRouter

# First party imports (Nair)
from nair.urls import include, path

# Local imports
from nair_crm.campaigns.api.views import CampaignViewSet

router = DefaultRouter()
router.register(r"campaigns", CampaignViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
