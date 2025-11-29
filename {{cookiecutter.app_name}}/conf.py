import django.conf


class AppSettings:
    """
    A holder for app-specific default settings that allows overriding via
    the project's settings.
    """

    def __getattribute__(self, attr: str):
        if attr == attr.upper():
            try:
                return getattr(django.conf.settings, attr)
            except AttributeError:
                pass
        return super().__getattribute__(attr)


class Settings(AppSettings):

    @property
    def {{ cookiecutter.app_label |upper }}_REQUIRED_SETTING(self):
        raise ValueError("Config value '{{ cookiecutter.app_label |upper }}_REQUIRED_SETTING' must be set.")


settings = Settings()
