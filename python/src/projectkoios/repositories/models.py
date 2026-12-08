"""Compatibility models for the provisional repositories package."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from projectkoios.repository.base import Repository, RepositoryWorktree

__all__: tuple[str, ...] = (
    "Repository",
    "RepositoryFile",
    "RepositoryWorktree",
)


@dataclass(frozen=True)
class RepositoryFile:
    repository_root: Path
    path: Path
    relative_path: Path
    text: str
    language: str
