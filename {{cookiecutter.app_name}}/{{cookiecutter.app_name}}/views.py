from django.shortcuts import render

from .conf import settings as app_settings


def index(request):
    return render(
        request,
        "{{ cookiecutter.app_label }}/index.html",
        {"app_title": app_settings.{{ cookiecutter.app_label | upper }}_TITLE},
    )
