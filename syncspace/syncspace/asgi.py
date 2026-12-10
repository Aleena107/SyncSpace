"""
ASGI config for syncspace project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/
"""

import os
from django.core.asgi import get_asgi_application
import socketio


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'syncspace.settings')
django_app = get_asgi_application()

from chat.socketio_events import sio
application = socketio.ASGIApp(sio, django_app)
