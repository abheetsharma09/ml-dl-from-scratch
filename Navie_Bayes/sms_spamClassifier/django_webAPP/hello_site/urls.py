"""URL routes for the SMS Spam Classifier website."""
from django.urls import path

from .views import home

urlpatterns = [
    path("", home, name="home"),
]
