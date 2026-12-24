from django.conf import settings as project_settings


class AppSettings:
    """App-level defaults, overridable in the Django project settings."""

    def __getattribute__(self, attr):
        if attr.isupper():
            try:
                return getattr(project_settings, attr)
            except AttributeError:
                pass
        return super().__getattribute__(attr)


class Settings(AppSettings):
    @property
    def {{ cookiecutter.app_label | upper }}_TITLE(self):
        return {{ cookiecutter.app_title | tojson }}


settings = Settings()
