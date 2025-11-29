from django.urls import path

from . import views
from .conf import settings as app_settings

app_name = "{{ cookiecutter.app_label }}"

urlpatterns = [
    path("", views.index, name="index"),
]
