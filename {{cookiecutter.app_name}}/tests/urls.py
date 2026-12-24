from django.contrib import admin
from django.urls import include, path
{% if cookiecutter.use_ninja == 'y' -%}
from ninja import NinjaAPI

from {{ cookiecutter.app_name }}.api import router

api = NinjaAPI(docs_url=None)
api.add_router("", router)
{% endif %}
urlpatterns = [
    path("admin/", admin.site.urls),
    {% if cookiecutter.use_ninja == 'y' -%}
    path("api/", api.urls),
    {% endif -%}
    path("", include("{{ cookiecutter.app_name }}.urls")),
]
