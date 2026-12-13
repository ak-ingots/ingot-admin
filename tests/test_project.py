import contextlib
import io
import os
import typing as t
import unittest
from unittest import mock

from ingots.defaults import Project
from ingots.defaults.cli import CommandRunner

import ingot_admin
from ingot_admin.__main__ import main
from ingot_admin.logging import AdminLoggingUnit
from ingot_admin.settings import AdminConfigs, AdminSettingsUnit


class ProjectTestCase(unittest.TestCase):
    @t.override
    def setUp(self) -> None:
        self.enterContext(mock.patch.dict(os.environ, clear=True))
        # the logging is not under test: keep the handlers of the test run
        self.enterContext(mock.patch("logging.config.dictConfig"))

    def run_project(self, *argv: str) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = CommandRunner(
                ingot_admin.AdminProject,
                ["--config", "IS_PRINT_CONFIGS=off", *argv],
            ).run()
        return code, out.getvalue()

    def test_the_project_extends_the_defaults(self) -> None:
        self.assertTrue(issubclass(ingot_admin.AdminProject, Project))
        self.assertIs(ingot_admin.AdminProject.settings.cls, AdminSettingsUnit)
        self.assertIs(ingot_admin.AdminProject.logging.cls, AdminLoggingUnit)
        self.assertIs(AdminSettingsUnit.configs.cls, AdminConfigs)

    def test_the_configs_of_the_addon_are_read(self) -> None:
        os.environ["INGOT_ADMIN_LOGGING_LEVEL"] = "debug"
        code, out = self.run_project("settings", "list")
        self.assertEqual(code, 0)
        self.assertIn("ADMIN_LOGGING_LEVEL = DEBUG\n", out)

    def test_the_logging_has_the_logger_of_the_addon(self) -> None:
        code, out = self.run_project(
            "--config", "ADMIN_LOGGING_LEVEL=warning", "logging", "info"
        )
        self.assertEqual(code, 0)
        self.assertIn("        ingot_admin:\n            level: 30\n", out)

    def test_the_addon_runs_on_its_own(self) -> None:
        os.environ["INGOT_IS_PRINT_CONFIGS"] = "off"
        with (
            mock.patch("sys.argv", ["ingot_admin", "logging", "info"]),
            contextlib.redirect_stdout(io.StringIO()) as out,
            self.assertRaises(SystemExit) as exit,
        ):
            main()
        self.assertEqual(exit.exception.code, 0)
        self.assertIn("ingot_admin:", out.getvalue())
