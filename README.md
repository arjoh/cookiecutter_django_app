# cookiecutter_django_app

A standalone Django project containing one reusable Django app, using the
coding conventions from [cookiecutter_pymodule](https://github.com/arjoh/cookiecutter_pymodule).

```sh
cookiecutter gh:arjoh/cookiecutter_django_app
```

The generated project uses Python 3.14, Poetry, Black (79 columns), isort,
Flake8, pre-commit, pytest-django, coverage and optional direnv. It includes
Django, django-environ, optional Django Ninja (enabled by default), a standalone
development configuration and a reusable application package. No app-specific
business models, database server or authentication integration are imposed.
