"""Generic repository identity data objects."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from projectkoios.base import DataObjectModel

__all__: tuple[str, ...] = ("Repository", "RepositoryWorktree")


@dataclass(frozen=True, slots=True)
class Repository(DataObjectModel):
    """Identify one repository independently of any local checkout."""

    name: str
    remote_url: str | None = None


@dataclass(frozen=True, slots=True)
class RepositoryWorktree(DataObjectModel):
    """Identify one local worktree for a repository by composition."""

    repository: Repository
    root: Path
