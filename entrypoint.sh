#!/bin/sh
set -e

echo "Waiting for PostgreSQL at ${POSTGRES_HOST}:${POSTGRES_PORT}..."
until nc -z "$POSTGRES_HOST" "$POSTGRES_PORT"; do
  sleep 1
done

echo "PostgreSQL is up. Running migrations..."
python manage.py migrate --noinput

echo "Ensuring admin user exists..."
python manage.py create_admin_user

echo "Ensuring demo user exists..."
python manage.py create_demo_user

echo "Seeding demo products..."
python manage.py seed_data

echo "Starting app: $*"
exec "$@"
