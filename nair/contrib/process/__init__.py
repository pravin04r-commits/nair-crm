"""Processes module (approvals and review process), grouped like nair.contrib."""

# First party imports (Nair)
from nair.menu import main_section_menu, settings_menu
from nair.utils.translation import gettext_lazy as _


@settings_menu.register
class ProcessSettings:
    """Settings menu entry for Review Processes."""

    title = _("Process Builder")
    icon = "/assets/icons/process-management.svg"
    order = 5
    items = []


@main_section_menu.register
class MyJobsSection:
    """Main sidebar section for user jobs."""

    section = "my_jobs"
    name = _("My Jobs")
    icon = "/assets/icons/jobs.svg"
    position = 5
