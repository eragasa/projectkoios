"""Portable semantic task boundaries for Project Koios."""

from __future__ import annotations

from projectkoios.tasks.base import Task
from projectkoios.tasks.docs.index import DevelopmentTask
from projectkoios.tasks.specializations import (
    ArchitectureTask,
    ImplementationTask,
)

__all__ = [
    "ArchitectureTask",
    "DevelopmentTask",
    "ImplementationTask",
    "Task",
]
