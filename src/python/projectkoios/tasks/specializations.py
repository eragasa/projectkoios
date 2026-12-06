"""Zero-additional-field Task specializations."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.tasks.docs.index import DevelopmentTask


@dataclass(frozen=True, slots=True)
class ArchitectureTask(DevelopmentTask):
    """Represent a development task that writes or revises architecture."""


@dataclass(frozen=True, slots=True)
class ImplementationTask(DevelopmentTask):
    """Represent a development task that implements reviewed behavior."""
