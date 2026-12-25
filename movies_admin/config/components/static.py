import os
from pathlib import Path

from config.components.paths import BASE_DIR

STATIC_URL = 'static/'
_static_root = os.environ.get('STATIC_ROOT')
STATIC_ROOT = Path(_static_root) if _static_root else BASE_DIR / 'static'
