"""Canonical non-executable Task records and graph edges."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Self

from projectkoios.base import DataObjectModel
from projectkoios.serialization.typed_values import SerializableValue
from projectkoios.tasks.base import Task, _TaskIdentifierValidator

_SHA256_PATTERN = re.compile(r"^[0-9a-f]{64}$")
_MAX_SAFE_BYTE_COUNT = 9_007_199_254_740_991


class _TaskMappingReader:
    """Read exact typed fields from one task-document mapping."""

    __slots__ = ("_values",)

    def __init__(self, *, values: Mapping[str, SerializableValue]) -> None:
        """Store one mapping for exact field reconstruction.

        Parameters
        ----------
        values
            Mapping whose fields are read without coercion or defaults.
        """

        if not isinstance(values, Mapping):
            raise TypeError("task values must be a mapping")
        self._values = values

    def require_keys(self, *, expected: set[str], label: str) -> None:
        """Require the mapping to contain exactly the declared fields.

        Parameters
        ----------
        expected
            Complete accepted field-name inventory.
        label
            Human-readable record label for failures.
        """

        if set(self._values) != expected:
            raise ValueError(f"{label} fields must be exact")

    def string(self, *, name: str, label: str) -> str:
        """Return one required nonempty exact string field.

        Parameters
        ----------
        name
            Field name to read.
        label
            Human-readable field label for failures.

        Returns
        -------
        str
            Required nonempty built-in string.
        """

        value: SerializableValue | None = self._values.get(name)
        if type(value) is not str or not value:
            raise TypeError(f"{label} must be a nonempty string")
        return value

    def optional_string(self, *, name: str, label: str) -> str | None:
        """Return one optional exact string field.

        Parameters
        ----------
        name
            Field name to read.
        label
            Human-readable field label for failures.

        Returns
        -------
        str | None
            Exact string or ``None``.
        """

        value: SerializableValue | None = self._values.get(name)
        if value is None:
            return None
        if type(value) is not str or not value:
            raise TypeError(f"{label} must be a nonempty string or None")
        return value

    def integer(self, *, name: str, label: str) -> int:
        """Return one required exact integer field.

        Parameters
        ----------
        name
            Field name to read.
        label
            Human-readable field label for failures.

        Returns
        -------
        int
            Required built-in integer.
        """

        value: SerializableValue | None = self._values.get(name)
        if type(value) is not int:
            raise TypeError(f"{label} must be an integer")
        return value

    def list_values(
        self,
        *,
        name: str,
        label: str,
    ) -> list[SerializableValue]:
        """Return one required built-in list field.

        Parameters
        ----------
        name
            Field name to read.
        label
            Human-readable field label for failures.

        Returns
        -------
        list[SerializableValue]
            Required source-ordered values.
        """

        value: SerializableValue | None = self._values.get(name)
        if type(value) is not list:
            raise TypeError(f"{label} must be a list")
        return value

    def string_tuple(self, *, name: str, label: str) -> tuple[str, ...]:
        """Return one exact tuple reconstructed from a string list.

        Parameters
        ----------
        name
            Field name to read.
        label
            Human-readable list label for failures.

        Returns
        -------
        tuple[str, ...]
            Source-ordered exact strings.
        """

        result: list[str] = []
        for value in self.list_values(name=name, label=label):
            if type(value) is not str or not value:
                raise TypeError(f"{label} values must be nonempty strings")
            result.append(value)
        return tuple(result)

    def mappings(
        self,
        *,
        name: str,
        label: str,
    ) -> tuple[Mapping[str, SerializableValue], ...]:
        """Return one exact tuple reconstructed from a mapping list.

        Parameters
        ----------
        name
            Field name to read.
        label
            Human-readable list label for failures.

        Returns
        -------
        tuple[Mapping[str, SerializableValue], ...]
            Source-ordered mapping values.
        """

        result: list[Mapping[str, SerializableValue]] = []
        for value in self.list_values(name=name, label=label):
            if not isinstance(value, Mapping):
                raise TypeError(f"{label} values must be mappings")
            result.append(value)
        return tuple(result)


@dataclass(frozen=True, slots=True)
class TaskSourceMaterial(DataObjectModel):
    """Represent one exact repository requirements source."""

    source_id: str
    role: str
    repository_path: str
    sha256: str
    byte_count: int

    def __post_init__(self) -> None:
        """Validate source identity and exact-byte evidence."""

        _TaskIdentifierValidator.local_id(
            value=self.source_id,
            label="source_id",
        )
        if self.role != "requirements_source":
            raise ValueError("source role must be requirements_source")
        if type(self.repository_path) is not str or not self.repository_path:
            raise TypeError("repository_path must be a nonempty string")
        if _SHA256_PATTERN.fullmatch(self.sha256) is None:
            raise ValueError("source sha256 must be lowercase hexadecimal")
        if (
            type(self.byte_count) is not int
            or self.byte_count < 0
            or self.byte_count > _MAX_SAFE_BYTE_COUNT
        ):
            raise ValueError(
                "source byte_count must be a nonnegative safe integer"
            )

    @classmethod
    def from_mapping(
        cls,
        *,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct one source from its exact mapping.

        Parameters
        ----------
        values
            Exact source-material field mapping.

        Returns
        -------
        TaskSourceMaterial
            Validated immutable source material.
        """

        reader: _TaskMappingReader = _TaskMappingReader(values=values)
        reader.require_keys(
            expected={
                "source_id",
                "role",
                "repository_path",
                "sha256",
                "byte_count",
            },
            label="task source material",
        )
        return cls(
            source_id=reader.string(name="source_id", label="source_id"),
            role=reader.string(name="role", label="source role"),
            repository_path=reader.string(
                name="repository_path",
                label="repository_path",
            ),
            sha256=reader.string(name="sha256", label="source sha256"),
            byte_count=reader.integer(
                name="byte_count",
                label="source byte_count",
            ),
        )

    def to_mapping(self) -> Mapping[str, SerializableValue]:
        """Return the exact source-material mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Canonical source-material fields.
        """

        return {
            "source_id": self.source_id,
            "role": self.role,
            "repository_path": self.repository_path,
            "sha256": self.sha256,
            "byte_count": self.byte_count,
        }


@dataclass(frozen=True, slots=True)
class TaskSourceBinding(DataObjectModel):
    """Bind one task statement to a declared requirements source."""

    source_id: str = field(
        metadata={
            "json_schema": {
                "minLength": 3,
                "maxLength": 80,
                "pattern": "^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$",
                "not": {
                    "anyOf": [
                        {"pattern": "^.*-[0-9]+$"},
                        {
                            "pattern": (
                                "^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-"
                                "[0-9a-f]{4}-[0-9a-f]{12}$"
                            )
                        },
                        {"pattern": "^[0-9a-f]{32,80}$"},
                    ]
                },
            }
        }
    )
    source_label: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 65536}}
    )

    def __post_init__(self) -> None:
        """Validate the local source reference and review label."""

        _TaskIdentifierValidator.local_id(
            value=self.source_id,
            label="source binding source_id",
        )
        if type(self.source_label) is not str or not self.source_label:
            raise TypeError("source_label must be a nonempty string")

    @classmethod
    def from_mapping(
        cls,
        *,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct one source binding from its exact mapping.

        Parameters
        ----------
        values
            Exact source-binding field mapping.

        Returns
        -------
        TaskSourceBinding
            Validated immutable source binding.
        """

        reader: _TaskMappingReader = _TaskMappingReader(values=values)
        reader.require_keys(
            expected={"source_id", "source_label"},
            label="task source binding",
        )
        return cls(
            source_id=reader.string(name="source_id", label="source_id"),
            source_label=reader.string(
                name="source_label",
                label="source_label",
            ),
        )

    def to_mapping(self) -> Mapping[str, SerializableValue]:
        """Return the exact source-binding mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Canonical source-binding fields.
        """

        return {
            "source_id": self.source_id,
            "source_label": self.source_label,
        }


@dataclass(frozen=True, slots=True)
class DevelopmentTask(Task):
    """Specialize a generic task with development planning fields."""

    changes: tuple[str, ...] = field(
        metadata={
            "json_schema": {"maxItems": 4096, "uniqueItems": True},
            "json_schema_items": {"minLength": 1, "maxLength": 65536},
        }
    )
    value: str | None = field(
        metadata={
            "json_schema": {
                "minLength": 3,
                "maxLength": 80,
                "pattern": "^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$",
                "not": {
                    "anyOf": [
                        {"pattern": "^.*-[0-9]+$"},
                        {
                            "pattern": (
                                "^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-"
                                "[0-9a-f]{4}-[0-9a-f]{12}$"
                            )
                        },
                        {"pattern": "^[0-9a-f]{32,80}$"},
                    ]
                },
            }
        }
    )
    estimated_size: str | None = field(
        metadata={"json_schema": {"enum": ["small", "medium", "large", None]}}
    )
    source_bindings: tuple[TaskSourceBinding, ...] = field(
        metadata={
            "json_schema": {
                "minItems": 1,
                "maxItems": 256,
                "uniqueItems": True,
            }
        }
    )

    def __post_init__(self) -> None:
        """Validate generic and development-specific task fields."""

        Task.__post_init__(self)
        self._validate_statements(label="changes", values=self.changes)
        if self.value is not None:
            _TaskIdentifierValidator.local_id(
                value=self.value,
                label="task value",
            )
        if self.estimated_size not in {None, "small", "medium", "large"}:
            raise ValueError("estimated_size is invalid")
        if not isinstance(self.source_bindings, tuple):
            raise TypeError("task source_bindings must be a tuple")
        if not self.source_bindings:
            raise ValueError("task source_bindings must be nonempty")
        if not all(
            isinstance(binding, TaskSourceBinding)
            for binding in self.source_bindings
        ):
            raise TypeError(
                "task source_bindings values must be TaskSourceBinding"
            )
        if len(set(self.source_bindings)) != len(self.source_bindings):
            raise ValueError("task source_bindings must be unique")

    @classmethod
    def from_mapping(
        cls,
        *,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct one task from its exact mapping.

        Parameters
        ----------
        values
            Exact development-task field mapping.

        Returns
        -------
        DevelopmentTask
            Validated immutable task.
        """

        reader: _TaskMappingReader = _TaskMappingReader(values=values)
        reader.require_keys(
            expected={
                "task_id",
                "title",
                "objective",
                "inputs",
                "outputs",
                "changes",
                "acceptance",
                "non_goals",
                "value",
                "estimated_size",
                "source_bindings",
            },
            label="development task",
        )
        return cls(
            task_id=reader.string(name="task_id", label="task_id"),
            title=reader.string(name="title", label="task title"),
            objective=reader.string(
                name="objective",
                label="task objective",
            ),
            inputs=reader.string_tuple(name="inputs", label="task inputs"),
            outputs=reader.string_tuple(
                name="outputs",
                label="task outputs",
            ),
            changes=reader.string_tuple(
                name="changes",
                label="task changes",
            ),
            acceptance=reader.string_tuple(
                name="acceptance",
                label="task acceptance",
            ),
            non_goals=reader.string_tuple(
                name="non_goals",
                label="task non_goals",
            ),
            value=reader.optional_string(name="value", label="task value"),
            estimated_size=reader.optional_string(
                name="estimated_size",
                label="estimated_size",
            ),
            source_bindings=tuple(
                TaskSourceBinding.from_mapping(values=value)
                for value in reader.mappings(
                    name="source_bindings",
                    label="task source_bindings",
                )
            ),
        )

    def to_mapping(self) -> Mapping[str, SerializableValue]:
        """Return the exact development-task mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Canonical task fields in schema order.
        """

        return {
            "task_id": self.task_id,
            "title": self.title,
            "objective": self.objective,
            "inputs": list(self.inputs),
            "outputs": list(self.outputs),
            "changes": list(self.changes),
            "acceptance": list(self.acceptance),
            "non_goals": list(self.non_goals),
            "value": self.value,
            "estimated_size": self.estimated_size,
            "source_bindings": [
                binding.to_mapping() for binding in self.source_bindings
            ],
        }


@dataclass(frozen=True, slots=True)
class TaskDecompositionEdge(DataObjectModel):
    """Assert one non-temporal parent-to-child contribution."""

    parent_task_id: str
    child_task_id: str
    contribution: str

    def __post_init__(self) -> None:
        """Validate edge endpoints and contribution evidence."""

        _TaskIdentifierValidator.local_id(
            value=self.parent_task_id,
            label="parent_task_id",
        )
        _TaskIdentifierValidator.local_id(
            value=self.child_task_id,
            label="child_task_id",
        )
        if self.parent_task_id == self.child_task_id:
            raise ValueError("decomposition edge must not be a self-edge")
        if type(self.contribution) is not str or not self.contribution:
            raise TypeError("decomposition contribution must be nonempty")

    @classmethod
    def from_mapping(
        cls,
        *,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct one decomposition edge from its exact mapping.

        Parameters
        ----------
        values
            Exact decomposition-edge field mapping.

        Returns
        -------
        TaskDecompositionEdge
            Validated immutable edge.
        """

        reader: _TaskMappingReader = _TaskMappingReader(values=values)
        reader.require_keys(
            expected={"parent_task_id", "child_task_id", "contribution"},
            label="task decomposition edge",
        )
        return cls(
            parent_task_id=reader.string(
                name="parent_task_id",
                label="parent_task_id",
            ),
            child_task_id=reader.string(
                name="child_task_id",
                label="child_task_id",
            ),
            contribution=reader.string(
                name="contribution",
                label="decomposition contribution",
            ),
        )

    def to_mapping(self) -> Mapping[str, SerializableValue]:
        """Return the exact decomposition-edge mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Canonical decomposition fields.
        """

        return {
            "parent_task_id": self.parent_task_id,
            "child_task_id": self.child_task_id,
            "contribution": self.contribution,
        }


@dataclass(frozen=True, slots=True)
class TaskDependencyEdge(DataObjectModel):
    """Assert one direct output-to-input prerequisite relationship."""

    prerequisite_task_id: str
    prerequisite_output: str
    dependent_task_id: str
    dependent_input: str
    rationale: str

    def __post_init__(self) -> None:
        """Validate edge endpoints and reviewable dependency evidence."""

        _TaskIdentifierValidator.local_id(
            value=self.prerequisite_task_id,
            label="prerequisite_task_id",
        )
        _TaskIdentifierValidator.local_id(
            value=self.dependent_task_id,
            label="dependent_task_id",
        )
        if self.prerequisite_task_id == self.dependent_task_id:
            raise ValueError("dependency edge must not be a self-edge")
        for label, value in (
            ("prerequisite_output", self.prerequisite_output),
            ("dependent_input", self.dependent_input),
            ("rationale", self.rationale),
        ):
            if type(value) is not str or not value:
                raise TypeError(f"dependency {label} must be nonempty")

    @classmethod
    def from_mapping(
        cls,
        *,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct one dependency edge from its exact mapping.

        Parameters
        ----------
        values
            Exact dependency-edge field mapping.

        Returns
        -------
        TaskDependencyEdge
            Validated immutable edge.
        """

        reader: _TaskMappingReader = _TaskMappingReader(values=values)
        reader.require_keys(
            expected={
                "prerequisite_task_id",
                "prerequisite_output",
                "dependent_task_id",
                "dependent_input",
                "rationale",
            },
            label="task dependency edge",
        )
        return cls(
            prerequisite_task_id=reader.string(
                name="prerequisite_task_id",
                label="prerequisite_task_id",
            ),
            prerequisite_output=reader.string(
                name="prerequisite_output",
                label="prerequisite_output",
            ),
            dependent_task_id=reader.string(
                name="dependent_task_id",
                label="dependent_task_id",
            ),
            dependent_input=reader.string(
                name="dependent_input",
                label="dependent_input",
            ),
            rationale=reader.string(
                name="rationale",
                label="dependency rationale",
            ),
        )

    def to_mapping(self) -> Mapping[str, SerializableValue]:
        """Return the exact dependency-edge mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Canonical dependency fields.
        """

        return {
            "prerequisite_task_id": self.prerequisite_task_id,
            "prerequisite_output": self.prerequisite_output,
            "dependent_task_id": self.dependent_task_id,
            "dependent_input": self.dependent_input,
            "rationale": self.rationale,
        }
