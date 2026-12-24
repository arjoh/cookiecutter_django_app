import environ
from django.core.exceptions import ImproperlyConfigured

env = environ.Env()


def list_setting(name, default=""):
    return [
        value.strip()
        for value in env.list(name, default=default.split(","))
        if value.strip()
    ]


def secret_key(debug):
    value = env.str("DJANGO_SECRET_KEY", default="")
    if value:
        return value
    if debug:
        return "local-development-only-not-for-production"
    raise ImproperlyConfigured("DJANGO_SECRET_KEY is required")


def databases(base_dir, debug):
    url = env.str("DATABASE_URL", default="")
    if url:
        return {"default": env.db_url_config(url)}
    if debug:
        return {
            "default": {
                "ENGINE": "django.db.backends.sqlite3",
                "NAME": base_dir / "db.sqlite3",
            }
        }
    raise ImproperlyConfigured("DATABASE_URL is required in production")
