"""The logging unit of the defaults with the logger of the addon."""

__all__ = ("AdminLoggingUnit",)

import typing as t

from ingots.defaults.logging import LoggingUnit

if t.TYPE_CHECKING:
    from .project import AdminProject


class AdminLoggingUnit(LoggingUnit):
    """
    The logging unit, with the logger of the addon, ``ingot_admin``, at
    ``ADMIN_LOGGING_LEVEL``.
    """

    project: "AdminProject"

    @t.override
    def build_loggers(self) -> dict[str, dict[str, t.Any]]:
        level = self.project.settings.configs.ADMIN_LOGGING_LEVEL
        addon = {"level": level, "handlers": ["default"], "propagate": False}
        return {**super().build_loggers(), "ingot_admin": addon}
