# ingot-admin

[![PyPI](https://img.shields.io/pypi/v/ingot-admin.svg)](https://pypi.org/project/ingot-admin/)
[![Python](https://img.shields.io/pypi/pyversions/ingot-admin.svg)](https://pypi.org/project/ingot-admin/)
[![ci](https://github.com/ak-ingots/ingot-admin/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ak-ingots/ingot-admin/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](https://github.com/ak-ingots/ingot-admin/blob/main/LICENSE)

<!-- Links must be absolute: this README also renders on PyPI. -->

The backend of an admin for the domains of an
[Ingots](https://github.com/ak-ingots/ingots) application: the business
entities of an addon, its users, groups and sessions, managed through one
generic API.

**Status:** pre-alpha: a skeleton, the project with its settings and
logging; the domains of the admin and their API are to come.

## For Consumers

### Install

```sh
uv add ingot-admin
```

### Integrate

An application of Ingots has its own configs, settings, logging and project;
each takes the class of the addon among its bases:

```python
# app/project.py
import typing as t

from ingot_admin import AdminProject
from ingot_admin.logging import AdminLoggingUnit
from ingot_admin.settings import AdminSettingsUnit
from ingot_admin.settings import AdminConfigs
from ingots.puer import Slot


class AppConfigs(AdminConfigs):
    pass


class AppSettingsUnit(AdminSettingsUnit):
    configs = Slot(AppConfigs)


class AppLoggingUnit(AdminLoggingUnit):
    project: "AppProject"


class AppProject(AdminProject):
    env_configs_prefix = "APP"
    settings = Slot(AppSettingsUnit)
    logging = Slot(AppLoggingUnit)
```

With other addons, their classes join the same bases:
`class AppConfigs(HttpConfigs, AdminConfigs)`, and so on, as the
[addon guide](https://github.com/ak-ingots/ingots/blob/main/docs/defaults/addon.md)
of Ingots shows. An application with this addon alone may inherit
`AdminProject` and nothing more.

The application runs through its own `__main__.py`:

```python
# app/__main__.py
import sys

from ingots.defaults.logging import configure_startup_logging
from ingots.defaults.cli import CommandRunner

from .project import AppProject

configure_startup_logging()
sys.exit(CommandRunner(AppProject).run())
```

```sh
uv run python -m app settings list    # the configs, ADMIN_* among them
```

### Configs

Set as environment variables with the prefix of the project
(`APP_ADMIN_LOGGING_LEVEL`), in a `--configs-file` or with `--config`.

| Name | Default | Meaning |
|---|---|---|
| `ADMIN_LOGGING_LEVEL` | `INFO` | the level of the logger of the addon, `ingot_admin` |

## Development

Requires [uv](https://docs.astral.sh/uv/) and `make`; uv fetches the
interpreters it needs.

```sh
make                 # the target list
make check           # everything CI runs: lint, test, coverage, wheel-test, cl-check
make format          # black
make all             # build the sdist and the wheel into dist/
```

- Every change users should know about adds a news fragment to `changelog.d/`
  (see [its README](https://github.com/ak-ingots/ingot-admin/blob/main/changelog.d/README.md)).
- A release is a pull request setting the version (`uv version X.Y.Z`) and
  collating the changelog (`make cl-build VERSION=X.Y.Z`), then the tag
  `vX.Y.Z` on `main`: the `release` workflow publishes the tested build to
  TestPyPI, tests it as installed from there, then
  publishes it to PyPI. Run by hand, it rehearses on TestPyPI only.
