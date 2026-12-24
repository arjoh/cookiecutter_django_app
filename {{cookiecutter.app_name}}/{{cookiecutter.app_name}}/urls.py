from django.urls import path

from . import views

app_name = "{{ cookiecutter.app_label }}"

urlpatterns = [
    path("", views.index, name="index"),
]
