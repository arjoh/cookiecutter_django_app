# {{ cookiecutter.app_title }}

{{ cookiecutter.description }}

## Development

Install Python 3.14 and [Poetry](https://python-poetry.org/docs/#installation).
To install the Poetry version used by this template with pipx, run
`pipx install poetry==2.5.2`.

From the project directory, choose how to create and activate your environment:

- **With direnv:** follow the optional setup below before installing dependencies.
- **Without direnv:** run `poetry env use 3.14` to create or select the Poetry environment.

Then install the dependencies:

```sh
poetry sync
{% if cookiecutter.init_git | lower != 'y' -%}
git init
git add .
{% endif -%}
poetry run pre-commit install
poetry run pre-commit run --all-files
```

Commit the generated `poetry.lock` with `pyproject.toml`. Once you have tests in
`tests/`, run them with `poetry run pytest`.

### Optional: direnv

Install [direnv](https://direnv.net/) and enable its hook for your shell
([shell setup](https://direnv.net/docs/hook.html)). Ensure `python3.14` is
available on your PATH. Before running `poetry sync`, review the generated
`.envrc` and run:

```sh
direnv allow
```

Direnv loads `.env` if present, creates a Python 3.14 virtual environment in
`.venv` if needed, and activates it. Run `poetry sync` after activation; Poetry
uses the active virtual environment to install dependencies. When you leave the
project, direnv restores your previous environment. Create your own `.env` with
`KEY=value` entries as needed; it is ignored by Git. If changes to `.env` are not
picked up, run `direnv reload`. Keep `.envrc` in version control, without secrets.
Without direnv, continue to use `poetry run` as usual.
{% if cookiecutter.project_type == 'site' -%}
## Run locally

```sh
export DJANGO_DEBUG=true
poetry run python manage.py migrate
poetry run python manage.py runserver
```

Open http://127.0.0.1:8000/; Django Admin is at `/admin/`.
{% if cookiecutter.use_ninja == 'y' -%}
The Ninja API is at `/api/`, with development docs at `/api/docs`.
{% endif %}

`config/` holds the site configuration, while `{{ cookiecutter.app_name }}/`
contains the single Django app. Both packages are included in the site wheel.

Copy `.env.example` to `.env` for optional direnv, or export the settings yourself.
Django-environ parses environment variables; it does not implicitly load a
.env file. Production requires `DJANGO_SECRET_KEY`, `DATABASE_URL` and suitable
hosts. Install the database driver for your selected backend, configure static
files and deploy behind HTTPS. SQLite is the local debug default.
{% else -%}
## Install the app in a Django project

Install the app package in your host project, then add
`{{ cookiecutter.app_name }}.apps.{{ cookiecutter.__app_name_camel }}Config`
to its `INSTALLED_APPS`. Include the app URLconf with
`include("{{ cookiecutter.app_name }}.urls")` if needed.
{% if cookiecutter.use_ninja == 'y' -%}
For Django Ninja, import `router` from `{{ cookiecutter.app_name }}.api` and
register it on the host project's `NinjaAPI` with `api.add_router("/prefix", router)`.
{% endif %}

There is no standalone site, `manage.py` or production database configuration.
Use `poetry run pytest` to test the app against the minimal host in
`tests/settings.py` and `tests/urls.py`. Only the reusable app package is
included in the wheel.
{% endif %}

Define project-overridable app defaults in `conf.py` and add models and admin
registrations in their respective packages. Import each model in
`models/__init__.py` and each admin module in `admin/__init__.py` for Django
discovery. Tests use an isolated in-memory SQLite database.

## Debug in VS Code

Install the Python and Python Debugger extensions. Use **Python: Select
Interpreter** to select the environment shown by
`poetry env info --executable`. Choose **Python: Current File**{% if cookiecutter.project_type == 'site' %} or **Django: Runserver**{% endif %} under **Run and Debug**, then press **F5**. Use **Debug Test** in
the Testing view to step through pytest tests.

