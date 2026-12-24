from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class {{ cookiecutter.__app_name_camel }}Config(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "{{ cookiecutter.app_name }}"
    label = "{{ cookiecutter.app_label }}"
    verbose_name = _({{ cookiecutter.app_title | tojson }})
