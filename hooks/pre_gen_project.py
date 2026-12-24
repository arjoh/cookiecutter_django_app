import keyword
import sys

app_name = {{ cookiecutter.app_name | tojson }}
app_label = {{ cookiecutter.app_label | tojson }}

for name in (app_name, app_label):
    if not name.isidentifier() or keyword.iskeyword(name) or not name.isascii():
        sys.exit(f"Invalid Python identifier: {name!r}")

if app_name in sys.stdlib_module_names or app_name in {
    "config", "tests", "django", "manage", "ninja", "environ", "pytest",
}:
    sys.exit("Choose an app name that does not conflict with project modules.")
if app_label in {"admin", "auth", "contenttypes", "sessions", "messages", "staticfiles"}:
    sys.exit("Choose an app label that does not conflict with Django.")
