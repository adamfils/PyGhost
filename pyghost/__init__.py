"""
PyGhost - A Python wrapper for Ghost Admin API

A modular, easy-to-use Python library for interacting with Ghost CMS Admin API.
"""

from .client import GhostClient
from .posts import Posts
from .exceptions import GhostAPIError, AuthenticationError, ValidationError

__version__ = "1.0.0"
__author__ = "PyGhost Contributors"
__all__ = ["GhostClient", "Posts", "GhostAPIError", "AuthenticationError", "ValidationError"]
