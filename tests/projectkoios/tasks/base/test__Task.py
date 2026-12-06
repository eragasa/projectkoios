"""Tests for the generic non-executable Task record."""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest
from projectkoios.tasks import Task
from projectkoios.tasks.docs.index import DevelopmentTask, TaskSourceBinding


def _task() -> Task:
    """Return one valid generic task fixture."""

    return Task(
        task_id="define-task-contract",
        title="Define the Task contract",
        objective="Keep only demonstrated generic task semantics.",
        inputs=("Current task evidence.",),
        outputs=("Reviewed generic Task contract.",),
        acceptance=("The contract is deterministic.",),
        non_goals=("Add source provenance.",),
    )


def test__task__round_trips_exact_mapping() -> None:
    """Generic Task preserves its exact bounded mapping."""

    task: Task = _task()

    assert Task.from_mapping(values=task.to_mapping()) == task
    assert task.to_mapping() == {
        "task_id": "define-task-contract",
        "title": "Define the Task contract",
        "objective": "Keep only demonstrated generic task semantics.",
        "inputs": ["Current task evidence."],
        "outputs": ["Reviewed generic Task contract."],
        "acceptance": ["The contract is deterministic."],
        "non_goals": ["Add source provenance."],
    }


def test__task__excludes_source_provenance() -> None:
    """Generic Task rejects undeclared source-provenance fields."""

    values = dict(_task().to_mapping())
    values["source_bindings"] = []

    with pytest.raises(ValueError, match="generic task fields must be exact"):
        Task.from_mapping(values=values)


def test__task__requires_semantic_identifier() -> None:
    """Generic Task rejects opaque sequence identifiers."""

    values = dict(_task().to_mapping())
    values["task_id"] = "task-1"

    with pytest.raises(
        ValueError,
        match="task_id must not be an opaque sequence counter",
    ):
        Task.from_mapping(values=values)


def test__task__requires_unique_statements() -> None:
    """Generic Task rejects duplicate statement values."""

    values = dict(_task().to_mapping())
    values["inputs"] = ["same", "same"]

    with pytest.raises(ValueError, match="task inputs values must be unique"):
        Task.from_mapping(values=values)


def test__task__is_immutable() -> None:
    """Generic Task state cannot be reassigned."""

    task: Task = _task()

    with pytest.raises(FrozenInstanceError):
        task.title = "Changed"  # type: ignore[misc]


def test__development_task__specializes_task() -> None:
    """Current DevelopmentTask retains its specialized compatibility fields."""

    task = DevelopmentTask(
        task_id="implement-task-contract",
        title="Implement the Task contract",
        objective="Implement the reviewed generic record.",
        inputs=("Reviewed generic Task contract.",),
        outputs=("Implemented generic Task record.",),
        acceptance=("Mapped tests pass.",),
        non_goals=("Change task document wire fields.",),
        changes=("Add projectkoios.tasks.base.Task.",),
        value="task-semantics",
        estimated_size="small",
        source_bindings=(
            TaskSourceBinding(
                source_id="task-architecture",
                source_label="Current Task architecture",
            ),
        ),
    )

    assert isinstance(task, Task)
    assert task.changes == ("Add projectkoios.tasks.base.Task.",)
    assert task.source_bindings[0].source_id == "task-architecture"
