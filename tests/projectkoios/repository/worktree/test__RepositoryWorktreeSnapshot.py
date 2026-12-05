"""Contracts for immutable repository-worktree task snapshots."""

from __future__ import annotations

from dataclasses import FrozenInstanceError
from pathlib import Path
from typing import cast

import pytest
from projectkoios.repository import (
    RepositoryWorktreeSnapshot as PackageRepositoryWorktreeSnapshot,
)
from projectkoios.repository.base import Repository, RepositoryWorktree
from projectkoios.repository.worktree import RepositoryWorktreeSnapshot
from projectkoios.tasks.docs.index import TasksDocumentIndex


def _task(repository_root: Path, path: str) -> TasksDocumentIndex:
    return TasksDocumentIndex.from_json((repository_root / path).read_bytes())


class TestRepositoryWorktreeSnapshot:
    """Own evidence for immutable worktree-to-Tasks association."""

    def test__construction__retains_worktree_and_allows_empty_tasks(
        self,
    ) -> None:
        worktree = RepositoryWorktree(
            repository=Repository(name="projectkoios"),
            root=Path("projectkoios"),
        )

        snapshot = RepositoryWorktreeSnapshot(worktree=worktree, tasks=())

        assert snapshot.worktree is worktree
        assert snapshot.tasks == ()

    def test__construction__retains_unique_tasks_in_source_order(
        self,
        repository_root: Path,
    ) -> None:
        first = _task(
            repository_root,
            "specs/json/tasks/typescript-task-domain.json",
        )
        second = _task(
            repository_root,
            "specs/json/tasks/version-management.json",
        )
        snapshot = RepositoryWorktreeSnapshot(
            worktree=RepositoryWorktree(
                repository=Repository(name="projectkoios"),
                root=repository_root,
            ),
            tasks=(first, second),
        )

        assert snapshot.tasks == (first, second)

    def test__construction__requires_exact_types(
        self,
        repository_root: Path,
    ) -> None:
        worktree = RepositoryWorktree(
            repository=Repository(name="projectkoios"),
            root=repository_root,
        )
        task = _task(
            repository_root,
            "specs/json/tasks/typescript-task-domain.json",
        )

        with pytest.raises(TypeError, match="RepositoryWorktree"):
            RepositoryWorktreeSnapshot(
                worktree=cast(RepositoryWorktree, object()),
                tasks=(),
            )
        with pytest.raises(TypeError, match="built-in tuple"):
            RepositoryWorktreeSnapshot(
                worktree=worktree,
                tasks=cast(tuple[TasksDocumentIndex, ...], [task]),
            )
        with pytest.raises(TypeError, match="TasksDocumentIndex"):
            RepositoryWorktreeSnapshot(
                worktree=worktree,
                tasks=cast(tuple[TasksDocumentIndex, ...], (object(),)),
            )

    def test__construction__rejects_duplicate_task_document_ids(
        self,
        repository_root: Path,
    ) -> None:
        task = _task(
            repository_root,
            "specs/json/tasks/typescript-task-domain.json",
        )

        with pytest.raises(ValueError, match="document IDs must be unique"):
            RepositoryWorktreeSnapshot(
                worktree=RepositoryWorktree(
                    repository=Repository(name="projectkoios"),
                    root=repository_root,
                ),
                tasks=(task, task),
            )

    def test__mutation__is_frozen_and_export_is_canonical(self) -> None:
        snapshot = RepositoryWorktreeSnapshot(
            worktree=RepositoryWorktree(
                repository=Repository(name="projectkoios"),
                root=Path("projectkoios"),
            ),
            tasks=(),
        )

        with pytest.raises(FrozenInstanceError):
            snapshot.tasks = ()  # type: ignore[misc]

        assert PackageRepositoryWorktreeSnapshot is RepositoryWorktreeSnapshot
