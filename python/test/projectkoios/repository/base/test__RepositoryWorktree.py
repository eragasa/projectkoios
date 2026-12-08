"""Class-owned contracts for generic ``RepositoryWorktree`` identity.

These routine software-verification tests establish repository composition,
local-root retention, and import compatibility. They perform no filesystem or
Git inspection.
"""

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


class TestRepositoryWorktree:
    """Own evidence for composed generic local-worktree identity."""

    def test__construction__composes_repository_and_local_root(self) -> None:
        """Retain one repository identity and its supplied checkout root.

        Dataclass field metadata and object identity are the independent
        composition oracles. Exact ``Path`` equality confirms no implicit path
        normalization. Passing does not establish that the path exists.
        """

        repository: Repository = Repository(
            name="projectkoios",
            remote_url="https://github.com/eragasa/projectkoios",
        )
        worktree: RepositoryWorktree = RepositoryWorktree(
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

    def test__composition__allows_shared_repository_identity(self) -> None:
        """Represent multiple local roots for one logical repository.

        Two independently constructed worktree values sharing the same
        repository object provide the one-to-many composition oracle. Passing
        does not inspect Git's own worktree registry.
        """

        repository: Repository = Repository(name="projectkoios")
        main: RepositoryWorktree = RepositoryWorktree(
            repository=repository,
            root=Path("projectkoios"),
        )
        topic: RepositoryWorktree = RepositoryWorktree(
            repository=repository,
            root=Path("worktrees/projectkoios/topic"),
        )

        assert main.repository is repository
        assert topic.repository is repository
        assert main.root != topic.root

    def test__mutation__is_frozen_and_slotted(self) -> None:
        """Reject mutation and per-instance dynamic attribute storage.

        ``FrozenInstanceError`` and absence of ``__dict__`` are independent
        dataclass and slots oracles. Passing does not validate filesystem
        permissions or immutability outside the record.
        """

        worktree: RepositoryWorktree = RepositoryWorktree(
            repository=Repository(name="projectkoios"),
            root=Path("projectkoios"),
        )

        with pytest.raises(FrozenInstanceError):
            worktree.root = Path("other")  # type: ignore[misc]

        assert not hasattr(worktree, "__dict__")

    def test__exports__preserve_supported_identity(self) -> None:
        """Expose the same class through supported package import paths.

        Object identity is the independent compatibility oracle. Passing does
        not authorize new aliases or guarantee compatibility beyond these two
        maintained imports.
        """

        assert PackageRepositoryWorktree is RepositoryWorktree
        assert CompatibilityRepositoryWorktree is RepositoryWorktree
