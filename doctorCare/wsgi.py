"""
WSGI config for doctorCare project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.2/howto/deployment/wsgi/
"""


import os
from django.core.wsgi import get_wsgi_application
from whitenoise import WhiteNoise

from doctorCare.doctorCare.settings import BASE_DIR

application = get_wsgi_application()
application = WhiteNoise(application, root=os.path.join(BASE_DIR, 'staticfiles'))
application.add_files(os.path.join(BASE_DIR, 'staticfiles'))
# For Vercel
app = application



