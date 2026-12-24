from django.conf import settings
from ninja import NinjaAPI, Schema

api = NinjaAPI(
    title={{ cookiecutter.app_title | tojson }},
    version={{ cookiecutter.version | tojson }},
    docs_url="/docs" if settings.DEBUG else None,
)


class Health(Schema):
    status: str


@api.get("/health", response=Health)
def health(request):
    return {"status": "ok"}
