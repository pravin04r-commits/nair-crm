"""
Version and metadata information for the keys module.
"""

# First party imports (Nair)
from nair.utils.translation import gettext_lazy as _

__version__ = "1.11.2"
__module_name__ = "Short Keys"
__release_date__ = ""
__description__ = _("Module providing customizable keyboard shortcuts.")
__icon__ = "keys/assets/icons/icon3.svg"

__1_11_2__ = _(
    "Tie shortcut keys to the user's company with all_objects lookups and sync company on "
    "user company change so shortcuts stay visible across active company switches."
)

__1_11_1__ = _(
    "Migrated signal and timezone imports to the nair shims, standardized first-party "
    "import groups, and added docstrings for pylint compliance; shortcuts unchanged."
)

__1_10_0__ = _(
    "Release 1.10: keyboard shortcuts ship under contrib with app label keys. "
    "URLs, registrations, shortcuts metadata, templates, and static paths "
    "updated from the legacy keys package layout."
)

__1_1_0__ = _(
    "Migrated from Django AppConfig to Nair AppLauncher and replaced Django"
    "utilities with nair.utils.decorators, nair.utils.translation, and nair.shortcuts where applicable."
)
