import os

from dotenv import load_dotenv
from split_settings.tools import include

from config.components.paths import CONFIG_DIR

load_dotenv(CONFIG_DIR / '.env')

include(
    '../components/paths.py',
    '../components/apps.py',
    '../components/database.py',
    '../components/i18n.py',
    '../components/static.py',
)

SECRET_KEY = os.environ.get('SECRET_KEY')
if not SECRET_KEY:
    raise RuntimeError('SECRET_KEY is not set')

DEBUG = os.environ.get('DEBUG', 'False') == 'True'

ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get('ALLOWED_HOSTS', '127.0.0.1,localhost').split(',')
    if host.strip()
]
