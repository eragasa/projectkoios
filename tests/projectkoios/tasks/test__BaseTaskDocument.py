"""Contracts for semantic documents associated with tasks."""

from __future__ import annotations

from dataclasses import dataclass

from projectkoios.docs.base.bibliography import BaseBibliography
from projectkoios.docs.base.section import BaseSection
from projectkoios.tasks.base import BaseTask
from projectkoios.tasks.document import BaseTaskDocument


@dataclass(frozen=True, slots=True)
class _Task(BaseTask):
    task_id: str

    def to_json(self) -> bytes:
        return b'{"task_id":"task-1"}\n'

    @classmethod
    def from_json(cls, wire: bytes) -> _Task:
        if wire != b'{"task_id":"task-1"}\n':
            raise ValueError("unexpected wire value")
        return cls(task_id="task-1")


@dataclass(frozen=True, slots=True)
class _TaskDocument(BaseTaskDocument[_Task]):
    task_id: str
    document_id: str = "document-1"
    title: str = "Task 1"
    author: str = "Author"
    sections: tuple[BaseSection, ...] = ()
    bibliography: BaseBibliography | None = None

    def to_json(self) -> bytes:
        return b'{"task_id":"task-1"}\n'

    @classmethod
    def from_json(cls, wire: bytes) -> _TaskDocument:
        if wire != b'{"task_id":"task-1"}\n':
            raise ValueError("unexpected wire value")
        return cls(task_id="task-1")

    def to_md(self) -> str:
        return "# Task 1\n"

    def to_tex(self) -> str:
        return "\\section{Task 1}\n"


def test__BaseTaskDocument__keeps_only_a_typed_task_identity() -> None:
    document = _TaskDocument(task_id="task-1")

    assert document.task_id == "task-1"
    assert not hasattr(document, "task")
