"""Class-owned contracts for generic ``Repository`` identity.

These routine software-verification tests establish immutable logical identity
and supported import compatibility. They do not inspect Git or remote services.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError, fields

import pytest
from projectkoios.base import DataObjectModel
from projectkoios.repositories.models import (
    Repository as CompatibilityRepository,
)
from projectkoios.repository import Repository as PackageRepository
from projectkoios.repository.base import Repository


class TestRepository:
    """Own evidence for path-free generic repository identity."""

    def test__construction__defines_identity_without_worktree(self) -> None:
        """Retain supplied name and remote identity without a local root.

        Dataclass field metadata is the independent shape oracle. Exact supplied
        values establish lossless retention, while absence of ``root`` protects
        the repository/worktree separation. Passing does not validate a remote.
        """

        repository: Repository = Repository(
            name="projectkoios",
            remote_url="https://github.com/eragasa/projectkoios",
        )

        assert isinstance(repository, DataObjectModel)
        assert tuple(field.name for field in fields(repository)) == (
            "name",
            "remote_url",
        )
        assert repository.name == "projectkoios"
        assert repository.remote_url == (
            "https://github.com/eragasa/projectkoios"
        )
        assert not hasattr(repository, "root")

    def test__mutation__is_frozen_and_slotted(self) -> None:
        """Reject mutation and per-instance dynamic attribute storage.

        ``FrozenInstanceError`` and absence of ``__dict__`` are independent
        dataclass and slots oracles. Passing does not establish deep
        immutability of arbitrary future field values.
        """

        repository: Repository = Repository(name="projectkoios")

        with pytest.raises(FrozenInstanceError):
            repository.name = "renamed"  # type: ignore[misc]

        assert not hasattr(repository, "__dict__")

    def test__exports__preserve_supported_identity(self) -> None:
        """Expose the same class through supported package import paths.

        Object identity is the independent compatibility oracle. Passing does
        not authorize new aliases or guarantee compatibility beyond these two
        maintained imports.
        """

        assert PackageRepository is Repository
        assert CompatibilityRepository is Repository
