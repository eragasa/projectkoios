"""Immutable task-content snapshot for one repository worktree."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.base import DataObjectModel
from projectkoios.repository.base import RepositoryWorktree
from projectkoios.tasks.docs.index import TasksDocumentIndex

__all__: tuple[str, ...] = ("RepositoryWorktreeSnapshot",)


@dataclass(frozen=True, slots=True)
class RepositoryWorktreeSnapshot(DataObjectModel):
    """Associate one worktree with source-ordered Tasks documents."""

    worktree: RepositoryWorktree
    tasks: tuple[TasksDocumentIndex, ...]

    def __post_init__(self) -> None:
        """Validate exact composed values and task identity uniqueness."""

        if type(self.worktree) is not RepositoryWorktree:
            raise TypeError("worktree must be RepositoryWorktree")
        if type(self.tasks) is not tuple:
            raise TypeError("tasks must be a built-in tuple")
        if not all(type(task) is TasksDocumentIndex for task in self.tasks):
            raise TypeError("tasks must contain TasksDocumentIndex values")
        document_ids: tuple[str, ...] = tuple(
            task.document_id for task in self.tasks
        )
        if len(set(document_ids)) != len(document_ids):
            raise ValueError("task document IDs must be unique")
