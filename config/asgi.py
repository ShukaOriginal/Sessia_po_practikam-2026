import os

from config.vendor import setup_vendor_path

setup_vendor_path()

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

application = get_asgi_application()
