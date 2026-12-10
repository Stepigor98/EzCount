from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "local-development-key"
DEBUG = True

ROOT_URLCONF = "calorie_counter.urls"
INSTALLED_APPS = ["food_diary"]
MIDDLEWARE = ["django.middleware.csrf.CsrfViewMiddleware"]

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
    }
]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

LANGUAGE_CODE = "en-us"
TIME_ZONE = "Europe/Riga"
USE_TZ = True
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
