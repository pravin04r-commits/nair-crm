"""
Deployment overrides for N.A.I.R. Solutions CRM.

Imported last from ``nair.settings.__init__`` so it can adjust values that
``base.py`` and ``local_settings.py`` have already defined.

Everything here is driven by environment variables, so the same file is safe
in local development (where the variables are absent and nothing changes) and
on Render / any other PaaS.
"""

import os

from nair.settings.base import (  # noqa: F401
    ALLOWED_HOSTS,
    CSRF_TRUSTED_ORIGINS,
    DEBUG,
)

# -----------------------------------------------------------------------------
# Host / CSRF configuration
#
# Render injects RENDER_EXTERNAL_HOSTNAME (e.g. "nair-crm.onrender.com").
# Append it so the app works without hand-editing ALLOWED_HOSTS after deploy.
# -----------------------------------------------------------------------------
RENDER_EXTERNAL_HOSTNAME = os.environ.get("RENDER_EXTERNAL_HOSTNAME")

if RENDER_EXTERNAL_HOSTNAME:
    if RENDER_EXTERNAL_HOSTNAME not in ALLOWED_HOSTS and "*" not in ALLOWED_HOSTS:
        ALLOWED_HOSTS = [*ALLOWED_HOSTS, RENDER_EXTERNAL_HOSTNAME]

    origin = f"https://{RENDER_EXTERNAL_HOSTNAME}"
    if origin not in CSRF_TRUSTED_ORIGINS:
        CSRF_TRUSTED_ORIGINS = [*CSRF_TRUSTED_ORIGINS, origin]

    # Used for Google Calendar push notifications and absolute links in email.
    if not os.environ.get("SITE_URL"):
        SITE_URL = origin

# -----------------------------------------------------------------------------
# Channels
#
# base.py hard-codes the Redis channel layer. Render's free tier has no Redis,
# so fall back to the in-memory layer unless REDIS_URL is explicitly provided.
#
# In-memory layer caveat: it is per-process, so real-time notifications only
# work reliably with a single worker. That is fine for a demo; set REDIS_URL
# and scale workers up once you move to a paid plan.
# -----------------------------------------------------------------------------
REDIS_URL = os.environ.get("REDIS_URL")

if REDIS_URL:
    CHANNEL_LAYERS = {
        "default": {
            "BACKEND": "channels_redis.core.RedisChannelLayer",
            "CONFIG": {"hosts": [REDIS_URL]},
        },
    }
else:
    CHANNEL_LAYERS = {
        "default": {"BACKEND": "channels.layers.InMemoryChannelLayer"},
    }

# -----------------------------------------------------------------------------
# Static files
#
# Django 5.1 removed STATICFILES_STORAGE in favour of STORAGES, so the setting
# in base.py is a no-op on Django 6. Re-declare it the modern way to get
# WhiteNoise's gzip/brotli compression back.
#
# CompressedStaticFilesStorage (not ...ManifestStaticFilesStorage) is used on
# purpose: manifest hashing hard-fails the build if any template references a
# static file that does not exist, which is a bad trade for a demo deploy.
# -----------------------------------------------------------------------------
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedStaticFilesStorage",
    },
}

# -----------------------------------------------------------------------------
# Security — only tightened when actually running behind HTTPS in production.
# -----------------------------------------------------------------------------
if not DEBUG:
    # Render terminates TLS at its proxy and forwards X-Forwarded-Proto.
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    USE_X_FORWARDED_HOST = True

    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_REFERRER_POLICY = "same-origin"

    # Redirect http -> https. Disable with SECURE_SSL_REDIRECT=0 if you put the
    # app behind your own proxy that already does this.
    SECURE_SSL_REDIRECT = os.environ.get("SECURE_SSL_REDIRECT", "1") == "1"

    # HSTS is opt-in: switching it on is hard to undo in browsers, so only
    # enable it once you are serving from your real domain.
    if os.environ.get("SECURE_HSTS_SECONDS"):
        SECURE_HSTS_SECONDS = int(os.environ["SECURE_HSTS_SECONDS"])
        SECURE_HSTS_INCLUDE_SUBDOMAINS = True
        SECURE_HSTS_PRELOAD = True

# -----------------------------------------------------------------------------
# Logging — stream to stdout so Render's log viewer picks it up.
# -----------------------------------------------------------------------------
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "simple": {"format": "{levelname} {asctime} {name} {message}", "style": "{"},
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "simple",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": os.environ.get("LOG_LEVEL", "INFO"),
    },
    "loggers": {
        "django.request": {
            "handlers": ["console"],
            "level": "ERROR",
            "propagate": False,
        },
    },
}
