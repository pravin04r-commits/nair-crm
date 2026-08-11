"""
URL patterns for mail API, consistent with core
"""

# Third-party imports (Django)
from rest_framework.routers import DefaultRouter

# First party imports (Nair)
from nair.urls import include, path

# Local imports
from .views import (
    NairMailAttachmentViewSet,
    NairMailConfigurationViewSet,
    NairMailTemplateViewSet,
    NairMailViewSet,
)

router = DefaultRouter()
router.register(r"mail-configurations", NairMailConfigurationViewSet)
router.register(r"mails", NairMailViewSet)
router.register(r"mail-attachments", NairMailAttachmentViewSet)
router.register(r"mail-templates", NairMailTemplateViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
