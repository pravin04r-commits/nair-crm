"""
Serializers for activity models
"""

from rest_framework import serializers

from nair.contrib.core.api.serializers import NairUserSerializer

from ..models import Activity


class ActivitySerializer(serializers.ModelSerializer):
    """Serializer for Activity model"""

    owner_details = NairUserSerializer(source="owner", read_only=True)
    meeting_host_details = NairUserSerializer(source="meeting_host", read_only=True)
    assigned_to_details = NairUserSerializer(
        source="assigned_to", many=True, read_only=True
    )
    participants_details = NairUserSerializer(
        source="participants", many=True, read_only=True
    )

    class Meta:
        """Meta class for ActivitySerializer"""

        model = Activity
        fields = "__all__"
