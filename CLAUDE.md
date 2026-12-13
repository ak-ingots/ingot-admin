# CLAUDE.md

Guidance for Claude Code in this repository. Keep it under 200 lines and do not
repeat what README, `docs/` or the ADRs say: link to them.

## What this is

`ingot-admin`: an addon of [Ingots](https://github.com/ak-ingots/ingots), the
backend of an admin for the business entities of the domains of an
application, a counterpart of the admin of Django with no interface. A
library (ADR 0003), Python >= 3.14, part of the
[ak-ingots](https://github.com/ak-ingots) ecosystem; the meta repository
`ingots-libs` holds the ecosystem-wide decisions in `docs/adr/`. Its design
is in `docs/design/admin/` of the meta repository.

## Layout

- `project.py`: `AdminProject`, with `AdminSettingsUnit` (`settings.py`, the
  configs `ADMIN_*` with it) and `AdminLoggingUnit`
  (`logging.py`, the logger `ingot_admin`).
- `tests/test_readme.py` runs the README for consumers. `python -m
  ingot_admin` runs the addon on its own (prefix `INGOT`).

## Commands

Everything goes through `make` (run `make` alone for the target list); uv
provides the environments and interpreters.

```bash
make check        # what CI runs: lint, test, coverage, wheel-test, cl-check
make lint         # black --check, isort --check, flake8, mypy --strict
make test         # unittest on the working tree
make coverage     # the same under coverage; fails below 99%
make wheel-test   # unittest on the built wheel, PYTHONS="3.14 3.15"
make format       # isort, black
```

One test: `uv run python -m unittest tests.test_canary.CanaryTestCase`.

## Rules

The rules of every package, the commits, GitHub, the releases, the code
and the comments, are in the `CLAUDE.md` of the meta repository
(`ingots-libs`, next to this one) and in its `docs/adr/`. Of this package:

- The supported interpreters are listed in three places with nothing linking
  them: `PYTHONS` in the Makefile, the classifiers and the `wheel` matrix in
  `.github/workflows/ci.yml`. Change them together.
- A unit lives in the `__init__.py` of its package, as in `ingots.defaults`,
  and a class takes the prefix `Admin`, so that an application imports it
  under its own name.
- The core knows nothing of the domains: a domain of an addon plugs into it
  from the addon, under its extra.

## Design

The settings it extends are documented in `ingots`:
`docs/defaults/settings.md` and `docs/defaults/addon.md`.
