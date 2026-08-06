#!/usr/bin/env bash

set -e

# Activate virtualenv if available
if [ -d "venv" ]; then
    source venv/bin/activate
fi

echo "Running database migrations..."
python manage.py migrate

echo "Creating superuser if needed..."
python manage.py shell -c "
import os
from django.contrib.auth import get_user_model

User = get_user_model()
username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com')
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', 'changeme123')

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print('Superuser created.')
else:
    print('Superuser already exists, skipping.')
"

echo "Starting gunicorn..."
exec gunicorn backend.wsgi:application \
    --config gunicorn.conf.py \
    --preload
