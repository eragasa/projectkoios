"""Tests for zero-additional-field Task specializations."""

from __future__ import annotations

from dataclasses import FrozenInstanceError, fields

import pytest
from projectkoios.serialization.typed_values import SerializableValue
from projectkoios.tasks import (
    ArchitectureTask,
    DevelopmentTask,
    ImplementationTask,
    Task,
)
from projectkoios.tasks.docs.index import TaskSourceBinding


def _mapping() -> dict[str, SerializableValue]:
    """Return one exact DevelopmentTask-compatible mapping."""

    return {
        "task_id": "write-reviewed-behavior",
        "title": "Write reviewed behavior",
        "objective": "Produce the reviewed deliverable.",
        "inputs": ["Reviewed requirements."],
        "outputs": ["Reviewed deliverable."],
        "changes": ["Write the requested deliverable."],
        "acceptance": ["Mapped checks pass."],
        "non_goals": ["Add unrelated behavior."],
        "value": "reviewed-behavior",
        "estimated_size": "small",
        "source_bindings": [
            {
                "source_id": "task-architecture",
                "source_label": "Reviewed requirements",
            }
        ],
    }


def _assert_specialization(
    *,
    task_type: type[ArchitectureTask] | type[ImplementationTask],
) -> None:
    """Assert one specialization adds no state or mapping fields."""

    task = task_type.from_mapping(values=_mapping())

    assert type(task) is task_type
    assert isinstance(task, DevelopmentTask)
    assert isinstance(task, Task)
    assert task.to_mapping() == _mapping()
    assert fields(task_type) == fields(DevelopmentTask)
    assert not hasattr(task, "__dict__")
    assert task.source_bindings == (
        TaskSourceBinding(
            source_id="task-architecture",
            source_label="Reviewed requirements",
        ),
    )


def test__architecture_task__is_zero_field_development_specialization() -> None:
    """ArchitectureTask inherits exact DevelopmentTask state and mapping."""

    _assert_specialization(task_type=ArchitectureTask)


def test__implementation_task__is_zero_field_development_specialization(
) -> None:
    """ImplementationTask inherits exact DevelopmentTask state and mapping."""

    _assert_specialization(task_type=ImplementationTask)


@pytest.mark.parametrize("task_type", [ArchitectureTask, ImplementationTask])
def test__task_specialization__reuses_development_validation(
    task_type: type[ArchitectureTask] | type[ImplementationTask],
) -> None:
    """Specializations reject values invalid for DevelopmentTask."""

    values = _mapping()
    values["task_id"] = "task-1"

    with pytest.raises(
        ValueError,
        match="task_id must not be an opaque sequence counter",
    ):
        task_type.from_mapping(values=values)


@pytest.mark.parametrize("task_type", [ArchitectureTask, ImplementationTask])
def test__task_specialization__is_frozen(
    task_type: type[ArchitectureTask] | type[ImplementationTask],
) -> None:
    """Specialization state cannot be reassigned."""

    task = task_type.from_mapping(values=_mapping())

    with pytest.raises(FrozenInstanceError):
        task.title = "Changed"  # type: ignore[misc]
