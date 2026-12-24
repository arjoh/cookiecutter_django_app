# cookiecutter_django_app

Generate a reusable Django app or a complete Django site, using the
coding conventions from [cookiecutter_pymodule](https://github.com/arjoh/cookiecutter_pymodule).

```sh
cookiecutter gh:arjoh/cookiecutter_django_app
```

Choose `project_type`:

- `app` (default): a reusable app package and an isolated Django test host.
  No standalone project configuration, `manage.py` or database environment settings.
- `site`: a standalone Django site with one application, `config/`,
  `manage.py`, django-environ and a development SQLite database.

Both use Python 3.14, Poetry, Black (79 columns), isort, Flake8, pre-commit,
pytest-django, coverage and optional direnv. Django Ninja is an independent
option (disabled by default). No business models, database server or
authentication integration are imposed.
