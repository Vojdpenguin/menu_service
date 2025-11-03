#!/usr/bin/env bash
set -e

echo "POSTGRES_HOST=$POSTGRES_HOST"
echo "POSTGRES_PORT=$POSTGRES_PORT"

host="${POSTGRES_HOST:-db}"
port="${POSTGRES_PORT:-5432}"

timeout=60
counter=0
until pg_isready -h "$host" -p "$port" >/dev/null 2>&1; do
  echo "Waiting for postgres at $host:$port..."
  sleep 1
  counter=$((counter+1))
  if [ $counter -ge $timeout ]; then
    echo "Postgres did not start in $timeout seconds!"
    exit 1
  fi
done

echo "Postgres is ready!"

python manage.py migrate --noinput

python manage.py runserver 0.0.0.0:8000
