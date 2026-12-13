"""
ingot-admin: The backend of an admin for the domains of an Ingots
application. An application inherits from :class:`AdminProject`, or joins
the units of the addon, ``settings`` and ``logging``, with those of its other
addons.
"""

__all__ = ("AdminProject",)

from .project import AdminProject
