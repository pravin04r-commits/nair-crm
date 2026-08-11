"""Django settings aggregation for the N.A.I.R. Solutions CRM project."""

from nair.settings.base import *
from nair.settings import nair_apps

# local_settings.py ships with the project (it defines ALLOWED_LANGUAGES).
# It is imported defensively so a packaging mistake degrades to "English only"
# instead of crashing the whole application at startup.
try:
    from nair.settings.local_settings import *
except ImportError:  # pragma: no cover
    import warnings

    warnings.warn(
        "nair/settings/local_settings.py not found — falling back to English only. "
        "Check that the file was committed and is not excluded by .gitignore.",
        RuntimeWarning,
    )
    ALLOWED_LANGUAGES = [("en", "English", "usa.webp")]

# Environment-driven deployment overrides (Render, Docker, any PaaS).
# Must be imported last so it can adjust values defined above.
from nair.settings.deploy import *
