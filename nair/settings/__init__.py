"""Django settings aggregation for the N.A.I.R. Solutions CRM project."""

from nair.settings.base import *
from nair.settings import nair_apps
from nair.settings.local_settings import *

# Environment-driven deployment overrides (Render, Docker, any PaaS).
# Must be imported last so it can adjust values defined above.
from nair.settings.deploy import *
