"""
Admin registration for the automations app
"""

# Third-party imports (Django)
from django.contrib import admin

# Local imports
from .models import AutomationCondition, AutomationRunLog, NairAutomation

# Register your automations models here.


@admin.register(NairAutomation)
class NairAutomationAdmin(admin.ModelAdmin):
    """Admin configuration for NairAutomation."""

    filter_horizontal = ("also_sent_to",)


admin.site.register(AutomationCondition)
admin.site.register(AutomationRunLog)
