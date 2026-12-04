from __future__ import annotations

from dataclasses import FrozenInstanceError, fields
from pathlib import Path

import pytest
from projectkoios.base import DataObjectModel
from projectkoios.repositories.models import (
    RepositoryWorktree as CompatibilityRepositoryWorktree,
)
from projectkoios.repository import (
    RepositoryWorktree as PackageRepositoryWorktree,
)
from projectkoios.repository.base import Repository, RepositoryWorktree


def test__RepositoryWorktree__composes_repository_and_local_root() -> None:
    repository = Repository(
        name="projectkoios",
        remote_url="https://github.com/eragasa/projectkoios",
    )
    worktree = RepositoryWorktree(
        repository=repository,
        root=Path("worktrees/projectkoios/topic"),
    )

    assert isinstance(worktree, DataObjectModel)
    assert not isinstance(worktree, Repository)
    assert tuple(field.name for field in fields(worktree)) == (
        "repository",
        "root",
    )
    assert worktree.repository is repository
    assert worktree.root == Path("worktrees/projectkoios/topic")


def test__RepositoryWorktree__allows_shared_repository_identity() -> None:
    repository = Repository(name="projectkoios")

    main = RepositoryWorktree(repository=repository, root=Path("projectkoios"))
    topic = RepositoryWorktree(
        repository=repository,
        root=Path("worktrees/projectkoios/topic"),
    )

    assert main.repository == topic.repository
    assert main.root != topic.root


def test__RepositoryWorktree__is_frozen_and_slotted() -> None:
    worktree = RepositoryWorktree(
        repository=Repository(name="projectkoios"),
        root=Path("projectkoios"),
    )

    with pytest.raises(FrozenInstanceError):
        worktree.root = Path("other")  # type: ignore[misc]

    assert not hasattr(worktree, "__dict__")


def test__RepositoryWorktree__has_canonical_and_compatibility_exports() -> None:
    assert PackageRepositoryWorktree is RepositoryWorktree
    assert CompatibilityRepositoryWorktree is RepositoryWorktree
