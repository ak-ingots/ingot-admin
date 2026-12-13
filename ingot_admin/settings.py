"""
The settings of the addon: its configs, named ``ADMIN_*``, and the settings
unit of the defaults with them.
"""

__all__ = ("AdminConfigs", "AdminSettingsUnit")

import logging

from ingots.defaults.settings import SettingsUnit
from ingots.defaults.settings.configs import Configs, LogLevelConfig
from ingots.puer import Slot


class AdminConfigs(Configs):
    """The configs of the defaults with those of the addon."""

    ADMIN_LOGGING_LEVEL = LogLevelConfig(logging.INFO)


class AdminSettingsUnit(SettingsUnit):
    """The settings unit, with the addon's :class:`AdminConfigs`."""

    configs = Slot(AdminConfigs)
