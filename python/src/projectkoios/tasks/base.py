"""Generic non-executable task records."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Self

from projectkoios.base import DataObjectModel
from projectkoios.serialization.typed_values import SerializableValue

_DOCUMENT_ID_PATTERN = re.compile(
    r"^projectkoios\.tasks\.[a-z][a-z0-9]*(?:[.-][a-z0-9]+)*$"
)
_LOCAL_ID_PATTERN = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
_GENERIC_COUNTER_PATTERN = re.compile(r"^.*-[0-9]+$")
_UUID_PATTERN = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-"
    r"[0-9a-f]{4}-[0-9a-f]{12}$"
)
_HASH_IDENTIFIER_PATTERN = re.compile(r"^[0-9a-f]{32,80}$")


class _TaskIdentifierValidator:
    """Validate readable task identifiers without generating them."""

    __slots__ = ()

    @classmethod
    def document_id(cls, *, value: str) -> None:
        """Validate one document-scoped semantic identifier.

        Parameters
        ----------
        value
            Candidate ``projectkoios.tasks`` document identifier.
        """

        if _DOCUMENT_ID_PATTERN.fullmatch(value) is None:
            raise ValueError("task document_id must be a semantic Tasks ID")

    @classmethod
    def local_id(cls, *, value: str, label: str) -> None:
        """Validate one stable human-readable document-local identifier.

        Parameters
        ----------
        value
            Candidate lowercase kebab-case semantic slug.
        label
            Human-readable identifier kind for failures.
        """

        if _LOCAL_ID_PATTERN.fullmatch(value) is None:
            raise ValueError(f"{label} must be a lowercase semantic slug")
        if _GENERIC_COUNTER_PATTERN.fullmatch(value) is not None:
            raise ValueError(f"{label} must not be an opaque sequence counter")
        if _UUID_PATTERN.fullmatch(value) is not None:
            raise ValueError(f"{label} must not be a UUID")
        if _HASH_IDENTIFIER_PATTERN.fullmatch(value) is not None:
            raise ValueError(f"{label} must not be a hash")


@dataclass(frozen=True, slots=True)
class Task(DataObjectModel):
    """Represent one generic bounded non-executable task.

    Source provenance is intentionally outside this generic record. A document
    or a specialized task may add provenance when its use case requires it.
    """

    task_id: str = field(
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
    title: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 65536}}
    )
    objective: str = field(
        metadata={"json_schema": {"minLength": 1, "maxLength": 65536}}
    )
    inputs: tuple[str, ...] = field(
        metadata={
            "json_schema": {"maxItems": 4096, "uniqueItems": True},
            "json_schema_items": {"minLength": 1, "maxLength": 65536},
        }
    )
    outputs: tuple[str, ...] = field(
        metadata={
            "json_schema": {"maxItems": 4096, "uniqueItems": True},
            "json_schema_items": {"minLength": 1, "maxLength": 65536},
        }
    )
    acceptance: tuple[str, ...] = field(
        metadata={
            "json_schema": {"maxItems": 4096, "uniqueItems": True},
            "json_schema_items": {"minLength": 1, "maxLength": 65536},
        }
    )
    non_goals: tuple[str, ...] = field(
        metadata={
            "json_schema": {
                "minItems": 1,
                "maxItems": 4096,
                "uniqueItems": True,
            },
            "json_schema_items": {"minLength": 1, "maxLength": 65536},
        }
    )

    def __post_init__(self) -> None:
        """Validate generic task identity and bounded statements."""

        _TaskIdentifierValidator.local_id(
            value=self.task_id,
            label="task_id",
        )
        for label, value in (
            ("title", self.title),
            ("objective", self.objective),
        ):
            if type(value) is not str or not value:
                raise TypeError(f"task {label} must be a nonempty string")
        for label, values in (
            ("inputs", self.inputs),
            ("outputs", self.outputs),
            ("acceptance", self.acceptance),
            ("non_goals", self.non_goals),
        ):
            self._validate_statements(label=label, values=values)
        if not self.non_goals:
            raise ValueError("task non_goals must be nonempty")

    @classmethod
    def from_mapping(
        cls,
        *,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct one generic task from its exact mapping.

        Parameters
        ----------
        values
            Exact generic-task field mapping.

        Returns
        -------
        Task
            Validated immutable generic task.
        """

        expected: set[str] = {
            "task_id",
            "title",
            "objective",
            "inputs",
            "outputs",
            "acceptance",
            "non_goals",
        }
        if not isinstance(values, Mapping):
            raise TypeError("task values must be a mapping")
        if set(values) != expected:
            raise ValueError("generic task fields must be exact")
        return cls(
            task_id=cls._string(values=values, name="task_id"),
            title=cls._string(values=values, name="title"),
            objective=cls._string(values=values, name="objective"),
            inputs=cls._string_tuple(values=values, name="inputs"),
            outputs=cls._string_tuple(values=values, name="outputs"),
            acceptance=cls._string_tuple(
                values=values,
                name="acceptance",
            ),
            non_goals=cls._string_tuple(values=values, name="non_goals"),
        )

    def to_mapping(self) -> Mapping[str, SerializableValue]:
        """Return the exact generic-task mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Canonical generic-task fields.
        """

        return {
            "task_id": self.task_id,
            "title": self.title,
            "objective": self.objective,
            "inputs": list(self.inputs),
            "outputs": list(self.outputs),
            "acceptance": list(self.acceptance),
            "non_goals": list(self.non_goals),
        }

    @staticmethod
    def _string(
        *,
        values: Mapping[str, SerializableValue],
        name: str,
    ) -> str:
        """Return one required nonempty exact string field."""

        value: SerializableValue | None = values.get(name)
        if type(value) is not str or not value:
            raise TypeError(f"task {name} must be a nonempty string")
        return value

    @staticmethod
    def _string_tuple(
        *,
        values: Mapping[str, SerializableValue],
        name: str,
    ) -> tuple[str, ...]:
        """Return one exact tuple reconstructed from a string list."""

        value: SerializableValue | None = values.get(name)
        if type(value) is not list:
            raise TypeError(f"task {name} must be a list")
        result: list[str] = []
        for item in value:
            if type(item) is not str or not item:
                raise TypeError(
                    f"task {name} values must be nonempty strings"
                )
            result.append(item)
        return tuple(result)

    @staticmethod
    def _validate_statements(
        *,
        label: str,
        values: tuple[str, ...],
    ) -> None:
        """Validate one immutable unique statement inventory."""

        if not isinstance(values, tuple):
            raise TypeError(f"task {label} must be a tuple")
        if not all(type(value) is str and value for value in values):
            raise TypeError(f"task {label} values must be nonempty strings")
        if len(set(values)) != len(values):
            raise ValueError(f"task {label} values must be unique")
