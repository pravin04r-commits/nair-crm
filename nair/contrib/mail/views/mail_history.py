"""
Mail History Views
"""

# Standard library imports
from functools import cached_property

# Third-party imports (Django)
from django.contrib.auth.mixins import LoginRequiredMixin

from nair.contrib.generics.views import NairListView, NairNavView, NairView

# First party imports (Nair)
from nair.urls import reverse_lazy
from nair.utils.decorators import (
    htmx_required,
    method_decorator,
    permission_required_or_denied,
)
from nair.utils.translation import gettext_lazy as _

# Local imports
from ..filters import NairMailHistoryFilter
from ..models import NairMail


@method_decorator(
    permission_required_or_denied(["mail.view_nairmail"]),
    name="dispatch",
)
class MailHistoryView(LoginRequiredMixin, NairView):
    """
    Settings page for mail history.
    """

    template_name = "mail_history/mail_history_view.html"
    nav_url = reverse_lazy("mail:mail_history_navbar_view")
    list_url = reverse_lazy("mail:mail_history_list_view")


@method_decorator(htmx_required, name="dispatch")
@method_decorator(
    permission_required_or_denied(["mail.view_nairmail"]),
    name="dispatch",
)
class MailHistoryNavbar(LoginRequiredMixin, NairNavView):
    """
    Navbar for mail history.
    """

    nav_title = _("Mail History")
    nav_description = _("Review emails sent and received through Nair.")
    search_url = reverse_lazy("mail:mail_history_list_view")
    main_url = reverse_lazy("mail:mail_history_view")
    nav_width = False
    all_view_types = False
    one_view_only = True
    filter_option = False
    reload_option = False
    border_enabled = False
    new_button = None


@method_decorator(htmx_required, name="dispatch")
@method_decorator(
    permission_required_or_denied(["mail.view_nairmail"]),
    name="dispatch",
)
class MailHistoryListView(LoginRequiredMixin, NairListView):
    """
    List view of all sent mails.
    """

    model = NairMail
    view_id = "mail-history-list"
    search_url = reverse_lazy("mail:mail_history_list_view")
    main_url = reverse_lazy("mail:mail_history_view")
    filterset_class = NairMailHistoryFilter
    table_width = False
    table_height_as_class = "h-[calc(_100vh_-_240px_)]"
    list_column_visibility = False
    bulk_export_option = False

    columns = [
        (_("To"), "to"),
        (_("Subject"), "subject"),
        (_("Status"), "mail_status"),
        (_("Sent By"), "send_by"),
        (_("Sent At"), "sent_at"),
    ]

    actions = [
        {
            "action": "Send Email",
            "src": "assets/icons/email_black.svg",
            "img_class": "w-4 h-4",
            "permission": "mail.add_nairmail",
            "hidden_if": lambda obj: obj.mail_status != "draft",
            "attrs": """
                hx-get="{get_edit_url}"
                hx-target="#nairModalBox"
                hx-swap="innerHTML"
                onclick="opennairModal()"
            """,
        },
        {
            "action": "Cancel",
            "src": "assets/icons/cancel.svg",
            "img_class": "w-4 h-4",
            "permission": "mail.add_nairmail",
            "hidden_if": lambda obj: obj.mail_status != "scheduled",
            "attrs": """
                hx-get="{get_edit_url}?cancel=true"
                hx-target="#nairModalBox"
                hx-swap="innerHTML"
                hx-trigger="click"
                onclick="opennairModal()"
            """,
        },
        {
            "action": "Snooze",
            "src": "assets/icons/clock.svg",
            "img_class": "w-4 h-4",
            "permission": "mail.add_nairmail",
            "hidden_if": lambda obj: obj.mail_status != "scheduled",
            "attrs": """
                hx-get="{get_reschedule_url}"
                hx-target="#modalBox"
                hx-swap="innerHTML"
                hx-trigger="click"
                onclick="openModal()"
            """,
        },
        {
            "action": "Delete",
            "src": "assets/icons/a4.svg",
            "img_class": "w-4 h-4",
            "permission": "mail.delete_nairmail",
            "attrs": """
                hx-post="{get_delete_url}?from=mail_history"
                hx-target="#modalBox"
                hx-swap="innerHTML"
                hx-trigger="click"
                hx-vals='{{"check_dependencies": "false"}}'
                onclick="openModal()"
            """,
        },
    ]

    @cached_property
    def col_attrs(self):
        """Open snapshot on subject click for non-draft mails."""
        if self.request.user.has_perm("mail.view_nairmail"):
            return [
                {
                    "subject": {
                        "hx-get": "{get_view_url}",
                        "hx-target": "#contentModalBox",
                        "hx-swap": "innerHTML",
                        "hx-push-url": "false",
                        "hx-on:click": "openContentModal();",
                        "style": "cursor:pointer",
                        "class": "hover:text-primary-600",
                    }
                }
            ]
        return []

    def get_queryset(self):
        return super().get_queryset().order_by("-sent_at", "-created_at")
