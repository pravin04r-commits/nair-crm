"""
API views for mail models

Follows core architecture: ModelViewSets with SearchFilterMixin and BulkOperationsMixin,
permissions, and swagger documentation.
"""

# Third-party imports (Django)
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework import permissions, viewsets

# First party imports (Nair)
from nair.api.mixins import BulkOperationsMixin, SearchFilterMixin
from nair.api.permissions import IsCompanyMember, IsOwnerOrAdmin

from ..models import (
    NairMail,
    NairMailAttachment,
    NairMailConfiguration,
    NairMailTemplate,
)

# Local imports
from .docs import MAIL_BULK_DELETE_DOCS, MAIL_BULK_UPDATE_DOCS, MAIL_SEARCH_FILTER_DOCS
from .serializers import (
    NairMailAttachmentSerializer,
    NairMailConfigurationSerializer,
    NairMailSerializer,
    NairMailTemplateSerializer,
)

# Common search parameter
search_param = openapi.Parameter(
    "search",
    openapi.IN_QUERY,
    description="Search term for full-text search across relevant fields",
    type=openapi.TYPE_STRING,
)


class NairMailConfigurationViewSet(
    SearchFilterMixin, BulkOperationsMixin, viewsets.ModelViewSet
):
    """ViewSet for NairMailConfiguration model"""

    queryset = NairMailConfiguration.objects.all().select_related(
        "company", "created_by"
    )
    serializer_class = NairMailConfigurationSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdmin]
    search_fields = [
        "type",
        "username",
        "from_email",
        "display_name",
        "host",
    ]
    filterset_fields = [
        "type",
        "is_primary",
        "company",
        "use_tls",
        "use_ssl",
        "mail_channel",
    ]

    @swagger_auto_schema(
        manual_parameters=[search_param], operation_description=MAIL_SEARCH_FILTER_DOCS
    )
    def list(self, request, *args, **kwargs):
        """List mail configurations with search and filter support."""
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(operation_description=MAIL_BULK_UPDATE_DOCS)
    def bulk_update(self, request, *args, **kwargs):
        """Update multiple mail configurations."""
        return super().bulk_update(request, *args, **kwargs)

    @swagger_auto_schema(operation_description=MAIL_BULK_DELETE_DOCS)
    def bulk_delete(self, request, *args, **kwargs):
        """Delete multiple mail configurations."""
        return super().bulk_delete(request, *args, **kwargs)


class NairMailViewSet(SearchFilterMixin, BulkOperationsMixin, viewsets.ModelViewSet):
    """ViewSet for NairMail model"""

    queryset = NairMail.objects.all().select_related(
        "sender", "content_type", "created_by", "company"
    )
    serializer_class = NairMailSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdmin]
    search_fields = ["subject", "to", "cc", "bcc", "mail_status"]
    filterset_fields = [
        "sender",
        "mail_status",
        "content_type",
        "object_id",
        "company",
        "created_by",
        "scheduled_at",
        "sent_at",
    ]

    @swagger_auto_schema(
        manual_parameters=[search_param], operation_description=MAIL_SEARCH_FILTER_DOCS
    )
    def list(self, request, *args, **kwargs):
        """List mail records with search and filter support."""
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(operation_description=MAIL_BULK_UPDATE_DOCS)
    def bulk_update(self, request, *args, **kwargs):
        """Update multiple mail records."""
        return super().bulk_update(request, *args, **kwargs)

    @swagger_auto_schema(operation_description=MAIL_BULK_DELETE_DOCS)
    def bulk_delete(self, request, *args, **kwargs):
        """Delete multiple mail records."""
        return super().bulk_delete(request, *args, **kwargs)


class NairMailAttachmentViewSet(
    SearchFilterMixin, BulkOperationsMixin, viewsets.ModelViewSet
):
    """ViewSet for NairMailAttachment model"""

    queryset = NairMailAttachment.objects.all().select_related(
        "mail", "created_by", "company"
    )
    serializer_class = NairMailAttachmentSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdmin]
    search_fields = ["mime_type"]
    filterset_fields = ["mail", "is_inline", "content_id", "company", "created_by"]

    @swagger_auto_schema(
        manual_parameters=[search_param], operation_description=MAIL_SEARCH_FILTER_DOCS
    )
    def list(self, request, *args, **kwargs):
        """List mail attachments with search and filter support."""
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(operation_description=MAIL_BULK_UPDATE_DOCS)
    def bulk_update(self, request, *args, **kwargs):
        """Update multiple mail attachments."""
        return super().bulk_update(request, *args, **kwargs)

    @swagger_auto_schema(operation_description=MAIL_BULK_DELETE_DOCS)
    def bulk_delete(self, request, *args, **kwargs):
        """Delete multiple mail attachments."""
        return super().bulk_delete(request, *args, **kwargs)


class NairMailTemplateViewSet(
    SearchFilterMixin, BulkOperationsMixin, viewsets.ModelViewSet
):
    """ViewSet for NairMailTemplate model"""

    queryset = NairMailTemplate.objects.all().select_related("company", "created_by")
    serializer_class = NairMailTemplateSerializer
    permission_classes = [permissions.IsAuthenticated, IsCompanyMember]
    search_fields = ["title", "body"]
    filterset_fields = ["company", "content_type", "created_by"]

    @swagger_auto_schema(
        manual_parameters=[search_param], operation_description=MAIL_SEARCH_FILTER_DOCS
    )
    def list(self, request, *args, **kwargs):
        """List mail templates with search and filter support."""
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(operation_description=MAIL_BULK_UPDATE_DOCS)
    def bulk_update(self, request, *args, **kwargs):
        """Update multiple mail templates."""
        return super().bulk_update(request, *args, **kwargs)

    @swagger_auto_schema(operation_description=MAIL_BULK_DELETE_DOCS)
    def bulk_delete(self, request, *args, **kwargs):
        """Delete multiple mail templates."""
        return super().bulk_delete(request, *args, **kwargs)
