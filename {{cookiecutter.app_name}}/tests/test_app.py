from django.apps import apps
from django.test import override_settings
from django.urls import reverse

from {{ cookiecutter.app_name }}.conf import settings as app_settings


def test_app_configuration():
    config = apps.get_app_config("{{ cookiecutter.app_label }}")
    assert config.name == "{{ cookiecutter.app_name }}"
    assert app_settings.{{ cookiecutter.app_label | upper }}_TITLE == {{ cookiecutter.app_title | tojson }}
    with override_settings({{ cookiecutter.app_label | upper }}_TITLE="Custom title"):
        assert app_settings.{{ cookiecutter.app_label | upper }}_TITLE == "Custom title"


def test_index(client):
    response = client.get(reverse("{{ cookiecutter.app_label }}:index"))
    assert response.status_code == 200{% if cookiecutter.use_ninja == 'y' %}


def test_health(client):
    assert client.get("/api/health").json() == {"status": "ok"}{% endif %}
