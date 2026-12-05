"""Semantic development-task documents and canonical JSON reconstruction."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Self

from projectkoios.base import DataObjectModel
from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.bibliography import Bibliography
from projectkoios.docs.latex.text import text_with_inline_equations_to_tex
from projectkoios.docs.lists.bulleted import BulletedList
from projectkoios.docs.paragraph import Paragraph
from projectkoios.docs.section import DocumentSection
from projectkoios.docs.tables import Table, TableCell, TableColumn, TableRow
from projectkoios.serialization.lists import DataList
from projectkoios.serialization.typed_values import SerializableValue

_TASK_SCHEMA_ID = (
    "https://projectkoios.com/specs/json/tasks/schema/v0/schema.json"
)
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


class _TaskIdentifierValidator:
    """Validate readable task-document identifiers without generating them."""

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

    source_id: str
    source_label: str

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
class DevelopmentTask(DataObjectModel):
    """Represent one bounded non-executable development task."""

    task_id: str
    title: str
    objective: str
    inputs: tuple[str, ...]
    outputs: tuple[str, ...]
    changes: tuple[str, ...]
    acceptance: tuple[str, ...]
    non_goals: tuple[str, ...]
    value: str | None
    estimated_size: str | None
    source_bindings: tuple[TaskSourceBinding, ...]

    def __post_init__(self) -> None:
        """Validate task identity, evidence, and bounded text fields."""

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
            ("changes", self.changes),
            ("acceptance", self.acceptance),
            ("non_goals", self.non_goals),
        ):
            if not isinstance(values, tuple):
                raise TypeError(f"task {label} must be a tuple")
            if not all(type(value) is str and value for value in values):
                raise TypeError(f"task {label} values must be nonempty strings")
            if len(set(values)) != len(values):
                raise ValueError(f"task {label} values must be unique")
        if not self.non_goals:
            raise ValueError("task non_goals must be nonempty")
        if self.value is not None:
            _TaskIdentifierValidator.local_id(
                value=self.value,
                label="task value",
            )
        if self.estimated_size not in {None, "small", "medium", "large"}:
            raise ValueError("estimated_size is invalid")
        if not self.source_bindings:
            raise ValueError("task source_bindings must be nonempty")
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


@dataclass(frozen=True, slots=True)
class TasksDocumentSection(DocumentSection):
    """Specialize universal sections for derived Tasks document content.

    Parameters
    ----------
    title
        Nonempty human-readable section title.
    content
        Nonempty ordered universal semantic component inventory.
    """

    def __post_init__(self) -> None:
        """Validate universal and Tasks-specific section invariants.

        Raises
        ------
        TypeError
            ``content`` is not an immutable tuple or contains an unsupported
            semantic component.
        ValueError
            ``title`` or ``content`` is empty.
        """

        DocumentSection.__post_init__(self)
        if not self.content:
            raise ValueError("tasks document section must contain content")


@dataclass(frozen=True, slots=True)
class TasksDocumentIndex(BaseDocument[TasksDocumentSection]):
    """Represent one complete authoritative development-task document.

    Parameters
    ----------
    schema_id
        Exact supported Tasks schema identity.
    schema_version
        Supported Tasks schema version, currently one.
    document_id
        Stable semantic Tasks document identity.
    document_version
        Human-authored document version.
    status
        Closed Tasks lifecycle status.
    title
        Human-readable document title.
    purpose
        Human-readable non-executable document purpose.
    source_materials
        Exact repository requirements-source evidence.
    tasks
        Nonempty immutable development-task inventory.
    decomposition_edges
        Explicit non-temporal contribution relationships.
    dependency_edges
        Explicit direct output-to-input prerequisite relationships.
    """

    schema_id: str
    schema_version: int
    document_id: str
    document_version: str
    status: str
    title: str
    purpose: str
    source_materials: tuple[TaskSourceMaterial, ...]
    tasks: tuple[DevelopmentTask, ...]
    decomposition_edges: tuple[TaskDecompositionEdge, ...]
    dependency_edges: tuple[TaskDependencyEdge, ...]
    sections: tuple[TasksDocumentSection, ...] = field(init=False)
    author: str | None = field(default=None, init=False)
    bibliography: Bibliography | None = field(default=None, init=False)

    def __post_init__(self) -> None:
        """Validate correlated identity, evidence, and graph invariants."""

        if self.schema_id != _TASK_SCHEMA_ID:
            raise ValueError("task schema identity is invalid")
        if self.schema_version != 1:
            raise ValueError("task schema_version must be 1")
        _TaskIdentifierValidator.document_id(value=self.document_id)
        for label, value in (
            ("document_version", self.document_version),
            ("status", self.status),
            ("title", self.title),
            ("purpose", self.purpose),
        ):
            if type(value) is not str or not value:
                raise TypeError(f"task document {label} must be nonempty")
        if self.status not in {"Draft", "Accepted", "Superseded"}:
            raise ValueError("task document status is invalid")
        if not self.source_materials:
            raise ValueError("task source_materials must be nonempty")
        if not self.tasks:
            raise ValueError("task document tasks must be nonempty")
        source_ids: tuple[str, ...] = tuple(
            source.source_id for source in self.source_materials
        )
        task_ids: tuple[str, ...] = tuple(task.task_id for task in self.tasks)
        if len(set(source_ids)) != len(source_ids):
            raise ValueError("task source_ids must be unique")
        if len(set(task_ids)) != len(task_ids):
            raise ValueError("task_ids must be unique within one document")
        self._validate_source_bindings(source_ids=set(source_ids))
        task_by_id: dict[str, DevelopmentTask] = {
            task.task_id: task for task in self.tasks
        }
        self._validate_decomposition(task_ids=set(task_ids))
        self._validate_dependencies(task_by_id=task_by_id)
        object.__setattr__(self, "sections", self._semantic_sections())

    @classmethod
    def _from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        """Reconstruct one complete document from its exact mapping.

        Parameters
        ----------
        values
            Exact document field mapping after strict JSON decoding.

        Returns
        -------
        TasksDocumentIndex
            Validated immutable task document.
        """

        reader: _TaskMappingReader = _TaskMappingReader(values=values)
        reader.require_keys(
            expected={
                "$schema",
                "schema_version",
                "document_id",
                "document_version",
                "status",
                "title",
                "purpose",
                "source_materials",
                "tasks",
                "decomposition_edges",
                "dependency_edges",
            },
            label="task document",
        )
        return cls(
            schema_id=reader.string(name="$schema", label="task schema"),
            schema_version=reader.integer(
                name="schema_version",
                label="schema_version",
            ),
            document_id=reader.string(
                name="document_id",
                label="document_id",
            ),
            document_version=reader.string(
                name="document_version",
                label="document_version",
            ),
            status=reader.string(name="status", label="status"),
            title=reader.string(name="title", label="title"),
            purpose=reader.string(name="purpose", label="purpose"),
            source_materials=tuple(
                TaskSourceMaterial.from_mapping(values=value)
                for value in reader.mappings(
                    name="source_materials",
                    label="task source_materials",
                )
            ),
            tasks=tuple(
                DevelopmentTask.from_mapping(values=value)
                for value in reader.mappings(
                    name="tasks",
                    label="tasks",
                )
            ),
            decomposition_edges=tuple(
                TaskDecompositionEdge.from_mapping(values=value)
                for value in reader.mappings(
                    name="decomposition_edges",
                    label="decomposition_edges",
                )
            ),
            dependency_edges=tuple(
                TaskDependencyEdge.from_mapping(values=value)
                for value in reader.mappings(
                    name="dependency_edges",
                    label="dependency_edges",
                )
            ),
        )

    def _mapping(self) -> Mapping[str, SerializableValue]:
        """Return the complete canonical document mapping.

        Returns
        -------
        Mapping[str, SerializableValue]
            Exact task-document fields in schema order.
        """

        return {
            "$schema": self.schema_id,
            "schema_version": self.schema_version,
            "document_id": self.document_id,
            "document_version": self.document_version,
            "status": self.status,
            "title": self.title,
            "purpose": self.purpose,
            "source_materials": [
                source.to_mapping() for source in self.source_materials
            ],
            "tasks": [task.to_mapping() for task in self.tasks],
            "decomposition_edges": [
                edge.to_mapping() for edge in self.decomposition_edges
            ],
            "dependency_edges": [
                edge.to_mapping() for edge in self.dependency_edges
            ],
        }

    def to_md(self) -> str:
        """Render the complete semantic Tasks document as Markdown.

        Returns
        -------
        str
            Deterministic Markdown ending in exactly one newline.
        """

        blocks: list[str] = [f"# {self.title}"]
        blocks.extend(
            section.to_md(heading_level=2).render().rstrip()
            for section in self.sections
        )
        return "\n\n".join(blocks) + "\n"

    def to_tex(self) -> str:
        """Render the complete semantic Tasks document as LaTeX.

        Returns
        -------
        str
            Deterministic LaTeX ending in exactly one newline.
        """

        blocks: list[str] = [
            f"\\section*{{{text_with_inline_equations_to_tex(self.title)}}}"
        ]
        blocks.extend(
            section.to_tex(section_level=0).render().rstrip()
            for section in self.sections
        )
        return "\n\n".join(blocks) + "\n"

    def _semantic_sections(self) -> tuple[TasksDocumentSection, ...]:
        """Construct the universal semantic view of task-specific records.

        Returns
        -------
        tuple[TasksDocumentSection, ...]
            Purpose, identity, source, task, decomposition, and dependency
            sections retaining source order for presentation only.
        """

        return (
            TasksDocumentSection(
                title="Purpose",
                content=(self._paragraph(text=self.purpose),),
            ),
            TasksDocumentSection(
                title="Identity and graph semantics",
                content=(
                    self._paragraph(
                        text=(
                            "Task IDs are stable human-readable slugs scoped "
                            "to this document. The complete reference is "
                            f"`{self.document_id}#<task_id>`. Array order does "
                            "not imply priority, execution order, or "
                            "dependency."
                        )
                    ),
                    self._paragraph(
                        text=(
                            "Decomposition states contribution to a composite "
                            "outcome. Dependencies are separate direct "
                            "output-to-input assertions. Neither relation "
                            "authorizes execution."
                        )
                    ),
                ),
            ),
            TasksDocumentSection(
                title="Requirements sources",
                content=(self._source_materials_table(),),
            ),
            TasksDocumentSection(
                title="Tasks",
                content=tuple(
                    self._task_section(task=task) for task in self.tasks
                ),
            ),
            TasksDocumentSection(
                title="Decomposition",
                content=(self._decomposition_table(),),
            ),
            TasksDocumentSection(
                title="Dependencies",
                content=(self._dependencies_component(),),
            ),
        )

    def _source_materials_table(self) -> Table[str]:
        """Return exact requirements-source evidence as a semantic table.

        Returns
        -------
        Table[str]
            Source-ordered source identity, path, digest, and byte-count rows.
        """

        return self._table(
            columns=("Source ID", "Repository path", "SHA-256", "Bytes"),
            rows=tuple(
                (
                    f"`{source.source_id}`",
                    source.repository_path,
                    f"`{source.sha256}`",
                    str(source.byte_count),
                )
                for source in self.source_materials
            ),
        )

    def _task_section(self, *, task: DevelopmentTask) -> TasksDocumentSection:
        """Return one task record as nested universal semantic sections.

        Parameters
        ----------
        task
            Source-ordered non-executable development-task record.

        Returns
        -------
        TasksDocumentSection
            Task objective, metadata, and field sections.
        """

        metadata: tuple[str, ...] = (
            f"Value: `{task.value}`" if task.value else "Value: None",
            (
                f"Estimated size: `{task.estimated_size}`"
                if task.estimated_size
                else "Estimated size: None"
            ),
            "Requirements bindings: "
            + ", ".join(
                f"`{binding.source_id}` ({binding.source_label})"
                for binding in task.source_bindings
            ),
        )
        field_sections: tuple[TasksDocumentSection, ...] = tuple(
            self._task_field_section(title=title, values=values)
            for title, values in (
                ("Inputs", task.inputs),
                ("Outputs", task.outputs),
                ("Changes", task.changes),
                ("Acceptance", task.acceptance),
                ("Non-goals", task.non_goals),
            )
        )
        return TasksDocumentSection(
            title=f"`{task.task_id}` — {task.title}",
            content=(
                self._paragraph(text=task.objective),
                self._bullet_list(items=metadata),
                *field_sections,
            ),
        )

    def _task_field_section(
        self,
        *,
        title: str,
        values: tuple[str, ...],
    ) -> TasksDocumentSection:
        """Return one source-ordered task field as a nested section.

        Parameters
        ----------
        title
            Human-readable task-field heading.
        values
            Immutable source-ordered field statements.

        Returns
        -------
        TasksDocumentSection
            Bulleted statements or an explicit empty assertion.
        """

        content: tuple[BulletedList | Paragraph, ...]
        if values:
            content = (self._bullet_list(items=values),)
        else:
            content = (self._paragraph(text="None asserted."),)
        return TasksDocumentSection(title=title, content=content)

    def _decomposition_table(self) -> Table[str]:
        """Return explicitly asserted decomposition as a semantic table.

        Returns
        -------
        Table[str]
            Source-ordered parent, child, and contribution rows.
        """

        return self._table(
            columns=("Parent task", "Child task", "Contribution"),
            rows=tuple(
                (
                    f"`{edge.parent_task_id}`",
                    f"`{edge.child_task_id}`",
                    edge.contribution,
                )
                for edge in self.decomposition_edges
            ),
        )

    def _dependencies_component(self) -> Table[str] | Paragraph:
        """Return direct dependencies or the explicit empty-graph statement.

        Returns
        -------
        Table[str] | Paragraph
            Direct prerequisite evidence, or a statement that none is asserted.
        """

        if not self.dependency_edges:
            return self._paragraph(
                text=(
                    "No prerequisite dependencies are asserted. Task and "
                    "array order does not imply execution order."
                )
            )
        return self._table(
            columns=(
                "Prerequisite task",
                "Required output",
                "Dependent task",
                "Consumed input",
                "Rationale",
            ),
            rows=tuple(
                (
                    f"`{edge.prerequisite_task_id}`",
                    edge.prerequisite_output,
                    f"`{edge.dependent_task_id}`",
                    edge.dependent_input,
                    edge.rationale,
                )
                for edge in self.dependency_edges
            ),
        )

    def _paragraph(self, *, text: str) -> Paragraph:
        """Return one text-only semantic paragraph.

        Parameters
        ----------
        text
            Nonempty paragraph text.

        Returns
        -------
        Paragraph
            Universal semantic paragraph.
        """

        return Paragraph(parts=(text,))

    def _bullet_list(self, *, items: tuple[str, ...]) -> BulletedList:
        """Return one nonempty non-ordinal semantic list.

        Parameters
        ----------
        items
            Nonempty immutable text-item inventory.

        Returns
        -------
        BulletedList
            Universal non-ordinal list of text-only paragraphs.
        """

        return BulletedList(
            items=DataList(
                items=tuple(self._paragraph(text=item) for item in items)
            )
        )

    def _table(
        self,
        *,
        columns: tuple[str, ...],
        rows: tuple[tuple[str, ...], ...],
    ) -> Table[str]:
        """Return one string-valued semantic table.

        Parameters
        ----------
        columns
            Ordered nonempty column names.
        rows
            Ordered rectangular string-valued rows.

        Returns
        -------
        Table[str]
            Immutable universal semantic table.
        """

        return Table(
            columns=DataList(
                items=tuple(TableColumn(name=name) for name in columns)
            ),
            rows=DataList(
                items=tuple(
                    TableRow(
                        cells=DataList(
                            items=tuple(
                                TableCell(value=value) for value in row
                            )
                        )
                    )
                    for row in rows
                )
            ),
        )

    def _validate_source_bindings(self, *, source_ids: set[str]) -> None:
        """Require every task source binding to resolve locally.

        Parameters
        ----------
        source_ids
            Complete unique source identifier inventory.
        """

        for task in self.tasks:
            for binding in task.source_bindings:
                if binding.source_id not in source_ids:
                    raise ValueError(
                        "task source binding must resolve to source_materials"
                    )

    def _validate_decomposition(self, *, task_ids: set[str]) -> None:
        """Validate asserted many-to-many decomposition as an acyclic graph.

        Parameters
        ----------
        task_ids
            Complete unique task identifier inventory.
        """

        pairs: list[tuple[str, str]] = []
        for edge in self.decomposition_edges:
            pair: tuple[str, str] = (
                edge.parent_task_id,
                edge.child_task_id,
            )
            if pair[0] not in task_ids or pair[1] not in task_ids:
                raise ValueError(
                    "decomposition endpoints must resolve to tasks"
                )
            pairs.append(pair)
        if len(set(pairs)) != len(pairs):
            raise ValueError("decomposition endpoint pairs must be unique")
        self._assert_acyclic(edges=tuple(pairs), label="decomposition")
        child_ids: set[str] = {child_id for _, child_id in pairs}
        root_ids: set[str] = task_ids - child_ids
        if len(root_ids) != 1:
            raise ValueError("decomposition must contain exactly one root task")
        root_id: str = next(iter(root_ids))
        reachable_ids: set[str] = {root_id}
        pending_ids: list[str] = [root_id]
        children_by_parent: dict[str, set[str]] = {}
        for parent_id, child_id in pairs:
            children_by_parent.setdefault(parent_id, set()).add(child_id)
        for children in children_by_parent.values():
            if len(children) < 2:
                raise ValueError(
                    "each decomposed task must have at least two children"
                )
        while pending_ids:
            current_parent_id: str = pending_ids.pop()
            for child_id in children_by_parent.get(
                current_parent_id,
                set(),
            ):
                if child_id not in reachable_ids:
                    reachable_ids.add(child_id)
                    pending_ids.append(child_id)
        if reachable_ids != task_ids:
            raise ValueError("every task must be reachable from the root task")

    def _validate_dependencies(
        self,
        *,
        task_by_id: dict[str, DevelopmentTask],
    ) -> None:
        """Validate direct output-to-input prerequisite assertions.

        Parameters
        ----------
        task_by_id
            Complete unique task inventory keyed by local identifier.
        """

        pairs: list[tuple[str, str]] = []
        for edge in self.dependency_edges:
            prerequisite: DevelopmentTask | None = task_by_id.get(
                edge.prerequisite_task_id
            )
            dependent: DevelopmentTask | None = task_by_id.get(
                edge.dependent_task_id
            )
            if prerequisite is None or dependent is None:
                raise ValueError("dependency endpoints must resolve to tasks")
            if edge.prerequisite_output not in prerequisite.outputs:
                raise ValueError(
                    "dependency prerequisite_output must match task outputs"
                )
            if edge.dependent_input not in dependent.inputs:
                raise ValueError(
                    "dependency dependent_input must match task inputs"
                )
            pairs.append(
                (edge.prerequisite_task_id, edge.dependent_task_id)
            )
        if len(set(pairs)) != len(pairs):
            raise ValueError("dependency endpoint pairs must be unique")
        self._assert_acyclic(edges=tuple(pairs), label="dependency")

    def _assert_acyclic(
        self,
        *,
        edges: tuple[tuple[str, str], ...],
        label: str,
    ) -> None:
        """Reject cycles without deriving any presentation ordering.

        Parameters
        ----------
        edges
            Directed endpoint pairs belonging to one relation kind.
        label
            Relation label used in failure messages.
        """

        adjacency: dict[str, set[str]] = {}
        indegree: dict[str, int] = {}
        for source_id, target_id in edges:
            adjacency.setdefault(source_id, set()).add(target_id)
            adjacency.setdefault(target_id, set())
            indegree.setdefault(source_id, 0)
            indegree[target_id] = indegree.get(target_id, 0) + 1
        ready_ids: list[str] = [
            node_id for node_id, degree in indegree.items() if degree == 0
        ]
        visited_count: int = 0
        while ready_ids:
            node_id: str = ready_ids.pop()
            visited_count += 1
            for target_id in adjacency[node_id]:
                indegree[target_id] -= 1
                if indegree[target_id] == 0:
                    ready_ids.append(target_id)
        if visited_count != len(indegree):
            raise ValueError(f"{label} graph must be acyclic")
