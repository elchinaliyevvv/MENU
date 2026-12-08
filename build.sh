#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate

# DJANGO_SUPERUSER_USERNAME / _EMAIL / _PASSWORD verilibsə admin yarat (artıq varsa keç)
if [[ -n "$DJANGO_SUPERUSER_USERNAME" && -n "$DJANGO_SUPERUSER_PASSWORD" ]]; then
  python manage.py createsuperuser --no-input || true
fi
