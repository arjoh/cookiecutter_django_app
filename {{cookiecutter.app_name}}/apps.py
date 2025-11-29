from django.apps import AppConfig


class {{ cookiecutter.__app_name_camel }}Config(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "{{ cookiecutter.app_name }}"
    label = "{{ cookiecutter.app_label }}"
