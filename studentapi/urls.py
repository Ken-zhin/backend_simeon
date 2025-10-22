"""Compatibility URLConf for the studentapi app.

The project includes 'studentapi.urls' but this repository uses a single-file
`url.py`. This module re-exports the `urlpatterns` to keep the project import
working without renaming files.
"""
from .url import urlpatterns

__all__ = ["urlpatterns"]
