import os
import sys

# Add your project directory to the sys.path
sys.path.insert(0, os.path.dirname(__file__))

# Tell the server where your Django settings are
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "revive_backend.settings")

# Boot up the Django application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
