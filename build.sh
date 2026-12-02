#!/usr/bin/env bash
# Build script used by Render on every deploy.
set -o errexit

pip install --upgrade pip
pip install -r requirements.txt

python student_information_system/manage.py collectstatic --no-input
python student_information_system/manage.py migrate --no-input

# Create the admin account on first deploy if the credentials are provided.
if [ -n "${DJANGO_SUPERUSER_USERNAME:-}" ] && [ -n "${DJANGO_SUPERUSER_PASSWORD:-}" ] && [ -n "${DJANGO_SUPERUSER_EMAIL:-}" ]; then
  python student_information_system/manage.py createsuperuser --noinput || true
fi
