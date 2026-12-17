"""Minimal Django settings for the SMS Spam Classifier website."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Quick-start development key (not for production).
SECRET_KEY = "dev-only-insecure-secret-key"

DEBUG = True

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# No extra apps needed for this simple page.
INSTALLED_APPS = []

# Enables CSRF protection for the POST form without needing a database.
MIDDLEWARE = [
    "django.middleware.csrf.CsrfViewMiddleware",
]

ROOT_URLCONF = "hello_site.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": False,
        "OPTIONS": {},
    },
]
