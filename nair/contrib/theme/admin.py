"""
Admin registration for the theme app
"""

# Third-party imports (Django)
from django.contrib import admin

# Local imports
from .models import CompanyTheme, NairColorTheme

# Register your theme models here.
admin.site.register(NairColorTheme)
admin.site.register(CompanyTheme)
