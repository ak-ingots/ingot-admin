"""The project of the addon: what an application inherits from."""

__all__ = ("AdminProject",)

from ingots.defaults import Project
from ingots.puer import Slot

from .logging import AdminLoggingUnit
from .settings import AdminSettingsUnit


class AdminProject(Project):
    """
    The project of the defaults with the addon's :class:`AdminSettingsUnit`
    and :class:`AdminLoggingUnit`. An application inherits from it and sets
    its own ``env_configs_prefix``; the addon run on its own
    (``python -m ingot_admin``) keeps the prefix of the defaults, ``INGOT``.
    """

    settings = Slot(AdminSettingsUnit)
    logging = Slot(AdminLoggingUnit)
