from __future__ import annotations

from dataclasses import FrozenInstanceError, fields

import pytest
from projectkoios.base import DataObjectModel
from projectkoios.repositories.models import (
    Repository as CompatibilityRepository,
)
from projectkoios.repository import Repository as PackageRepository
from projectkoios.repository.base import Repository


def test__Repository__defines_logical_identity_without_a_worktree() -> None:
    repository = Repository(
        name="projectkoios",
        remote_url="https://github.com/eragasa/projectkoios",
    )

    assert isinstance(repository, DataObjectModel)
    assert tuple(field.name for field in fields(repository)) == (
        "name",
        "remote_url",
    )
    assert repository.name == "projectkoios"
    assert repository.remote_url == "https://github.com/eragasa/projectkoios"
    assert not hasattr(repository, "root")


def test__Repository__is_frozen_and_slotted() -> None:
    repository = Repository(name="projectkoios")

    with pytest.raises(FrozenInstanceError):
        repository.name = "renamed"  # type: ignore[misc]

    assert not hasattr(repository, "__dict__")


def test__Repository__has_canonical_and_compatibility_exports() -> None:
    assert PackageRepository is Repository
    assert CompatibilityRepository is Repository
