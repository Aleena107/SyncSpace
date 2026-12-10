@echo off
cd syncspace
python manage.py makemigrations
python manage.py migrate
uvicorn syncspace.asgi:application --host 0.0.0.0 --port 8000 --reload
