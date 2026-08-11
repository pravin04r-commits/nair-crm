"""Django admin configuration for mail models."""

# Third-party imports (Django)
from django.contrib import admin

# Local imports
from .models import (
    NairMail,
    NairMailAttachment,
    NairMailConfiguration,
    NairMailTemplate,
)

# Register your mail models here.

admin.site.register(NairMailConfiguration)
admin.site.register(NairMail)
admin.site.register(NairMailAttachment)
admin.site.register(NairMailTemplate)
