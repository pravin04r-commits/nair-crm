"""
This module defines the system models for the Nair platform,
including settings and about system information.
"""

# Standard library imports
import logging

# First party imports (Nair)
from nair.db import models
from nair.registry.permission_registry import permission_exempt_model
from nair.utils.translation import gettext_lazy as _

# Local imports
from .base import NairCoreModel

logger = logging.getLogger(__name__)


class NairSettings(models.Model):
    """
    Nair Settings model for permission management
    """

    class Meta:
        """
        Meta options for the NairSettings model.
        """

        managed = False
        default_permissions = ()
        permissions = (("can_view_nair_settings", _("Can View Global Settings")),)
        verbose_name = _("Global Settings")


class NairAboutSystem(models.Model):
    """
    Nair About System model for permission management
    """

    class Meta:
        """
        Meta options for the NairAboutSystem model.
        """

        managed = False
        default_permissions = ()
        permissions = (("can_view_nair_about_system", _("Can View About System")),)
        verbose_name = _("About System")


@permission_exempt_model
class ActiveTab(NairCoreModel):
    """
    ActiveTab
    """

    path = models.CharField(max_length=256)
    tab_target = models.CharField(max_length=256)
