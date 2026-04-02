#!/bin/sh
set -e

echo "Waiting for PostgreSQL..."
while ! python -c "
import socket
s = socket.socket()
s.connect(('db', 5432))
s.close()
"; do
  sleep 1
done

echo "PostgreSQL started"

python manage.py migrate
python manage.py collectstatic --noinput

if [ -f /app/init_db/001_init.sql ]; then
  echo "Loading test data from SQL..."
  PGPASSWORD=$DB_PASSWORD psql \
    -h $DB_HOST \
    -p $DB_PORT \
    -U $DB_USER \
    -d $DB_NAME \
    -f /app/init_db/001_init.sql || true
fi

exec gunicorn webjournal.wsgi:application --bind 0.0.0.0:8000