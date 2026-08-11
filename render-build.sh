#!/usr/bin/env bash
# Render build script for N.A.I.R. Solutions CRM.
# Runs on every deploy: install deps, collect static, apply migrations,
# and (optionally) seed the first admin user.
set -o errexit
set -o nounset
set -o pipefail

echo "==> Installing Python dependencies"
pip install --upgrade pip
pip install -r requirements.txt
pip install "uvicorn[standard]"

echo "==> Collecting static files"
python manage.py collectstatic --noinput

echo "==> Applying database migrations"
python manage.py migrate --noinput

# Seed an initial superuser when credentials are supplied via the dashboard.
# The command is a no-op if the username already exists, so it is safe to
# leave enabled across redeploys.
if [ -n "${DJANGO_SUPERUSER_USERNAME:-}" ] && [ -n "${DJANGO_SUPERUSER_PASSWORD:-}" ]; then
  echo "==> Ensuring admin user '${DJANGO_SUPERUSER_USERNAME}' exists"
  python manage.py create_nair_user \
    --first_name "${DJANGO_SUPERUSER_FIRST_NAME:-Admin}" \
    --last_name  "${DJANGO_SUPERUSER_LAST_NAME:-User}" \
    --username   "${DJANGO_SUPERUSER_USERNAME}" \
    --password   "${DJANGO_SUPERUSER_PASSWORD}" \
    --email      "${DJANGO_SUPERUSER_EMAIL:-admin@nairsolutions.in}" \
    --phone      "${DJANGO_SUPERUSER_PHONE:-0000000000}"
else
  echo "==> Skipping admin seed (DJANGO_SUPERUSER_USERNAME/PASSWORD not set)"
fi

echo "==> Build complete"
