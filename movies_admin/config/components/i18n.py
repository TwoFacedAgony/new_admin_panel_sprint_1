from config.components.paths import BASE_DIR

LANGUAGE_CODE = 'ru-RU'

LANGUAGES = [
    ('ru', 'Russian'),
    ('en', 'English'),
]

LOCALE_PATHS = [BASE_DIR / 'movies' / 'locale']

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True
