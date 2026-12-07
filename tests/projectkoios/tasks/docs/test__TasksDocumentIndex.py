"""Contracts for semantic development-task document reconstruction."""

from __future__ import annotations

import copy
import json
from collections.abc import Mapping
from pathlib import Path

import jsonschema
import pytest
from projectkoios.base import DataObjectModel
from projectkoios.docs.base.document import BaseDocument
from projectkoios.docs.lists.bulleted import BulletedList
from projectkoios.docs.section import DocumentSection
from projectkoios.docs.tables import Table
from projectkoios.serialization.mapping_json import (
    TypedJsonMappingDeserializer,
)
from projectkoios.serialization.typed_values import SerializableValue
from projectkoios.tasks.docs.index import (
    TasksDocumentIndex,
    TasksDocumentSection,
    TaskSourceMaterial,
)


class TestTasksDocumentIndex:
    """Own task identity, decomposition, and dependency invariants."""

    def test__document__constructs_decomposed_task_document(
        self,
        task_document: TasksDocumentIndex,
    ) -> None:
        """Construct one rooted decomposition with no invented dependencies.

        Parameters
        ----------
        task_document
            Representative reconstructed semantic Tasks document.

        Notes
        -----
        The explicit root and two children are the independent oracle. Passing
        establishes semantic reconstruction and the validity of an empty
        prerequisite graph; it does not authorize execution of any task.
        """

        document: TasksDocumentIndex = task_document

        assert isinstance(document, DataObjectModel)
        assert isinstance(document, BaseDocument)
        assert all(
            isinstance(section, (TasksDocumentSection, DocumentSection))
            for section in document.sections
        )
        assert isinstance(document.sections[2].content[0], Table)
        tasks_section: TasksDocumentSection = document.sections[3]
        first_task: object = tasks_section.content[0]
        assert isinstance(first_task, TasksDocumentSection)
        assert isinstance(first_task.content[1], BulletedList)
        assert document.author is None
        assert document.bibliography is None
        assert document.document_id == "projectkoios.tasks.example"
        assert tuple(task.task_id for task in document.tasks) == (
            "deliver-example",
            "define-contract",
            "verify-contract",
        )
        assert document.dependency_edges == ()

    def test__from_json__round_trips_complete_task_document(
        self,
        task_document: TasksDocumentIndex,
    ) -> None:
        """Round-trip every semantic record through canonical JSON.

        Parameters
        ----------
        task_document
            Representative reconstructed semantic Tasks document.

        Notes
        -----
        Equality with the original immutable document is the oracle. Passing
        establishes complete reconstruction, not schema-catalog publication.
        """

        document: TasksDocumentIndex = task_document

        reconstructed: TasksDocumentIndex = TasksDocumentIndex.from_json(
            document.to_json()
        )

        assert reconstructed == document
        assert reconstructed.to_dict() == document.to_dict()

    def test__rendering__uses_derived_universal_sections(
        self,
        task_document: TasksDocumentIndex,
    ) -> None:
        """Render task-specific records through universal semantic sections.

        Parameters
        ----------
        task_document
            Representative reconstructed semantic Tasks document.

        Notes
        -----
        The semantic view is derived from the existing Tasks wire fields. It
        grants no execution, scheduling, dispatch, or authorization meaning.
        """

        document: TasksDocumentIndex = task_document

        markdown: str = document.to_md()
        latex: str = document.to_tex()

        assert markdown.startswith("# Example task document\n")
        assert "## Purpose" in markdown
        assert "## Identity and graph semantics" in markdown
        assert "## Requirements sources" in markdown
        assert "### `deliver-example` — Deliver the example" in markdown
        assert "#### Inputs\n\nNone asserted." in markdown
        assert "## Decomposition" in markdown
        assert "## Dependencies" in markdown
        assert "Neither relation authorizes execution." in markdown
        assert r"\section*{Example task document}" in latex
        assert r"\section{Purpose}" in latex
        assert r"\subsection{`deliver-example` — Deliver the example}" in latex
        assert r"\begin{tabular}" in latex

    def test__from_dict__rejects_opaque_sequence_task_id(
        self,
        task_document: TasksDocumentIndex,
    ) -> None:
        """Reject a generic counter that obscures continuing task intent.

        Parameters
        ----------
        task_document
            Representative valid Tasks document copied for mutation.

        Notes
        -----
        ``task-0001`` is intentionally schema-shaped but semantically opaque.
        Rejection establishes the concrete family's identity convention; it
        cannot prove that every accepted semantic slug is clear to a human.
        """

        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(task_document.to_dict())
        )
        tasks_value: SerializableValue = values["tasks"]
        if type(tasks_value) is not list:
            raise AssertionError("test task inventory must be a list")
        root_value: SerializableValue = tasks_value[0]
        if type(root_value) is not dict:
            raise AssertionError("test root task must be a mapping")
        root_value["task_id"] = "task-0001"
        edges_value: SerializableValue = values["decomposition_edges"]
        if type(edges_value) is not list:
            raise AssertionError("test edge inventory must be a list")
        for edge_value in edges_value:
            if type(edge_value) is not dict:
                raise AssertionError("test edge must be a mapping")
            edge_value["parent_task_id"] = "task-0001"

        with pytest.raises(ValueError, match="opaque sequence counter"):
            TasksDocumentIndex.from_dict(values)

    def test__from_dict__rejects_unary_decomposition(
        self,
        task_document: TasksDocumentIndex,
    ) -> None:
        """Reject decomposition that merely renames one child as a parent.

        Parameters
        ----------
        task_document
            Representative valid Tasks document copied for mutation.

        Notes
        -----
        Removing one root edge leaves a single child and is the independent
        negative oracle. The invariant prevents unary chains while allowing
        leaves to terminate decomposition.
        """

        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(task_document.to_dict())
        )
        edges_value: SerializableValue = values["decomposition_edges"]
        if type(edges_value) is not list:
            raise AssertionError("test edge inventory must be a list")
        del edges_value[1]
        tasks_value: SerializableValue = values["tasks"]
        if type(tasks_value) is not list:
            raise AssertionError("test task inventory must be a list")
        del tasks_value[2]

        with pytest.raises(ValueError, match="at least two children"):
            TasksDocumentIndex.from_dict(values)

    def test__from_dict__requires_direct_output_to_input_dependency(
        self,
        task_document: TasksDocumentIndex,
    ) -> None:
        """Accept a dependency only when both endpoint statements match.

        Parameters
        ----------
        task_document
            Representative valid Tasks document copied for mutation.

        Notes
        -----
        The prerequisite output is copied into the dependent input before the
        edge is asserted. Successful reconstruction establishes referential
        binding; it does not prove that the dependency is necessary.
        """

        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(task_document.to_dict())
        )
        tasks_value: SerializableValue = values["tasks"]
        if type(tasks_value) is not list:
            raise AssertionError("test task inventory must be a list")
        dependent_value: SerializableValue = tasks_value[2]
        if type(dependent_value) is not dict:
            raise AssertionError("test dependent task must be a mapping")
        dependent_value["inputs"] = ["One contract."]
        values["dependency_edges"] = [
            {
                "prerequisite_task_id": "define-contract",
                "prerequisite_output": "One contract.",
                "dependent_task_id": "verify-contract",
                "dependent_input": "One contract.",
                "rationale": (
                    "Verification consumes the exact contract under review."
                ),
            }
        ]

        document: TasksDocumentIndex = TasksDocumentIndex.from_dict(values)

        assert len(document.dependency_edges) == 1

    def test__from_dict__rejects_dependency_without_declared_output(
        self,
        task_document: TasksDocumentIndex,
    ) -> None:
        """Reject a plausible edge that invents prerequisite evidence.

        Parameters
        ----------
        task_document
            Representative valid Tasks document copied for mutation.

        Notes
        -----
        The edge names an output absent from the prerequisite task. Rejection
        is the oracle that fluent rationale cannot substitute for an explicit
        source-side output contract.
        """

        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(task_document.to_dict())
        )
        tasks_value: SerializableValue = values["tasks"]
        if type(tasks_value) is not list:
            raise AssertionError("test task inventory must be a list")
        dependent_value: SerializableValue = tasks_value[2]
        if type(dependent_value) is not dict:
            raise AssertionError("test dependent task must be a mapping")
        dependent_value["inputs"] = ["An invented artifact."]
        values["dependency_edges"] = [
            {
                "prerequisite_task_id": "define-contract",
                "prerequisite_output": "An invented artifact.",
                "dependent_task_id": "verify-contract",
                "dependent_input": "An invented artifact.",
                "rationale": "The generated sequence claims this is needed.",
            }
        ]

        with pytest.raises(ValueError, match="must match task outputs"):
            TasksDocumentIndex.from_dict(values)

    def test__schema__rejects_byte_count_above_safe_integer(
        self,
        task_document: TasksDocumentIndex,
        repository_root: Path,
    ) -> None:
        """Keep the authoritative wire contract within exact JS integers."""

        schema_path: Path = (
            repository_root / "specs/json/tasks/schema/v0/schema.json"
        )
        schema_values: Mapping[str, SerializableValue] = (
            TypedJsonMappingDeserializer().deserialize(
                schema_path.read_bytes()
            )
        )
        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(task_document.to_dict())
        )
        source_values: SerializableValue = values["source_materials"]
        if type(source_values) is not list:
            raise AssertionError("test source inventory must be a list")
        source: SerializableValue = source_values[0]
        if type(source) is not dict:
            raise AssertionError("test source must be a mapping")
        source["byte_count"] = 9_007_199_254_740_992

        with pytest.raises(jsonschema.ValidationError):
            jsonschema.Draft202012Validator(dict(schema_values)).validate(
                values
            )

    def test__fixtures__accept_rooted_decomposition(
        self,
        repository_root: Path,
    ) -> None:
        """Accept the maintained minimal rooted-decomposition fixture.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplying schema and fixture files.

        Notes
        -----
        Schema validation followed by semantic reconstruction is the oracle.
        Source-byte evidence is intentionally tested through the configured
        validator rather than this isolated semantic fixture.
        """

        schema_path: Path = (
            repository_root / "specs/json/tasks/schema/v0/schema.json"
        )
        document_path: Path = (
            repository_root / "fixtures/tasks/valid-rooted-decomposition.json"
        )
        deserializer: TypedJsonMappingDeserializer = (
            TypedJsonMappingDeserializer()
        )
        schema_values: Mapping[str, SerializableValue] = (
            deserializer.deserialize(schema_path.read_bytes())
        )
        document_values: Mapping[str, SerializableValue] = (
            deserializer.deserialize(document_path.read_bytes())
        )

        jsonschema.Draft202012Validator(dict(schema_values)).validate(
            dict(document_values)
        )
        reconstructed: TasksDocumentIndex = TasksDocumentIndex.from_json(
            document_path.read_bytes()
        )

        assert reconstructed.document_id == "projectkoios.tasks.fixture"
        assert len(reconstructed.decomposition_edges) == 3
        assert reconstructed.dependency_edges == ()

    def test__fixtures__reject_opaque_identifiers(
        self,
        repository_root: Path,
    ) -> None:
        """Reject counter, UUID, and hash-shaped task identifiers.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplying schema and fixture files.

        Notes
        -----
        Each invalid identifier replaces one child ID and its decomposition
        reference. Schema rejection is the independent oracle; no identifier
        generation behavior is introduced.
        """

        fixture_root: Path = repository_root / "fixtures/tasks"
        deserializer: TypedJsonMappingDeserializer = (
            TypedJsonMappingDeserializer()
        )
        schema_values: Mapping[str, SerializableValue] = (
            deserializer.deserialize(
                (
                    repository_root / "specs/json/tasks/schema/v0/schema.json"
                ).read_bytes()
            )
        )
        base_values: Mapping[str, SerializableValue] = deserializer.deserialize(
            (fixture_root / "valid-rooted-decomposition.json").read_bytes()
        )
        case_values: Mapping[str, SerializableValue] = deserializer.deserialize(
            (fixture_root / "invalid-identifiers.json").read_bytes()
        )
        identifiers_value: SerializableValue | None = case_values.get(
            "identifiers"
        )
        if type(identifiers_value) is not list:
            raise AssertionError("invalid identifiers must be a list")
        validator: jsonschema.Draft202012Validator = (
            jsonschema.Draft202012Validator(dict(schema_values))
        )

        for identifier_value in identifiers_value:
            if type(identifier_value) is not str:
                raise AssertionError("invalid identifier must be a string")
            document: dict[str, SerializableValue] = copy.deepcopy(
                dict(base_values)
            )
            tasks_value: SerializableValue | None = document.get("tasks")
            edges_value: SerializableValue | None = document.get(
                "decomposition_edges"
            )
            if type(tasks_value) is not list or type(edges_value) is not list:
                raise AssertionError("task fixture inventories must be lists")
            task_value: SerializableValue = tasks_value[1]
            edge_value: SerializableValue = edges_value[0]
            if type(task_value) is not dict or type(edge_value) is not dict:
                raise AssertionError("task fixture entries must be mappings")
            task_value["task_id"] = identifier_value
            edge_value["child_task_id"] = identifier_value

            assert not validator.is_valid(document), identifier_value

    def test__from_dict__rejects_disconnected_task(
        self,
        task_document: TasksDocumentIndex,
    ) -> None:
        """Reject a declared task disconnected from the decomposition root.

        Parameters
        ----------
        task_document
            Representative valid Tasks document copied for mutation.

        Notes
        -----
        A third leaf is appended without a decomposition edge while the root
        retains two valid children. The disconnected task becomes a second
        root, so exact-root rejection is the structural oracle.
        """

        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(task_document.to_dict())
        )
        tasks_value: SerializableValue = values["tasks"]
        if type(tasks_value) is not list:
            raise AssertionError("test task inventory must be a list")
        source_task: SerializableValue = tasks_value[1]
        if type(source_task) is not dict:
            raise AssertionError("test task must be a mapping")
        extra_task: dict[str, SerializableValue] = copy.deepcopy(source_task)
        extra_task["task_id"] = "review-contract"
        extra_task["title"] = "Review the contract"
        tasks_value.append(extra_task)

        with pytest.raises(ValueError, match="exactly one root task"):
            TasksDocumentIndex.from_dict(values)

    def test__from_dict__rejects_decomposition_cycle(
        self,
        task_document: TasksDocumentIndex,
    ) -> None:
        """Reject cyclic decomposition without assigning execution meaning.

        Parameters
        ----------
        task_document
            Representative valid Tasks document copied for mutation.

        Notes
        -----
        The root retains two children while two descendants form a cycle.
        Acyclicity is the independent structural oracle.
        """

        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(task_document.to_dict())
        )
        tasks_value: SerializableValue = values["tasks"]
        if type(tasks_value) is not list:
            raise AssertionError("test task inventory must be a list")
        third_task: SerializableValue = copy.deepcopy(tasks_value[1])
        if type(third_task) is not dict:
            raise AssertionError("test task must be a mapping")
        third_task["task_id"] = "review-contract"
        third_task["title"] = "Review the contract"
        tasks_value.append(third_task)
        values["decomposition_edges"] = [
            {
                "parent_task_id": "deliver-example",
                "child_task_id": "define-contract",
                "contribution": "Defines the outcome.",
            },
            {
                "parent_task_id": "deliver-example",
                "child_task_id": "verify-contract",
                "contribution": "Verifies the outcome.",
            },
            {
                "parent_task_id": "define-contract",
                "child_task_id": "review-contract",
                "contribution": "Introduces one cycle direction.",
            },
            {
                "parent_task_id": "review-contract",
                "child_task_id": "define-contract",
                "contribution": "Closes the prohibited cycle.",
            },
        ]

        with pytest.raises(ValueError, match="graph must be acyclic"):
            TasksDocumentIndex.from_dict(values)

    def test__fixtures__accept_direct_output_to_input_dependency(
        self,
        repository_root: Path,
    ) -> None:
        """Reconstruct the shared direct-dependency fixture."""

        document_path: Path = (
            repository_root / "fixtures/tasks/valid-direct-dependency.json"
        )

        document: TasksDocumentIndex = TasksDocumentIndex.from_json(
            document_path.read_bytes()
        )

        assert len(document.dependency_edges) == 1
        assert document.to_dict() == json.loads(document_path.read_bytes())

    def test__from_dict__rejects_duplicate_decomposition_endpoint_pair(
        self,
        task_document: TasksDocumentIndex,
    ) -> None:
        """Reject repeated parent and child identities with changed prose."""

        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(task_document.to_dict())
        )
        edges_value: SerializableValue = values["decomposition_edges"]
        if type(edges_value) is not list:
            raise AssertionError("test edge inventory must be a list")
        duplicate: SerializableValue = copy.deepcopy(edges_value[0])
        if type(duplicate) is not dict:
            raise AssertionError("test edge must be a mapping")
        duplicate["contribution"] = "Different prose for the same endpoints."
        edges_value.append(duplicate)

        with pytest.raises(ValueError, match="endpoint pairs must be unique"):
            TasksDocumentIndex.from_dict(values)

    def test__from_dict__rejects_duplicate_dependency_endpoint_pair(
        self,
        repository_root: Path,
    ) -> None:
        """Reject repeated prerequisite and dependent task identities."""

        document_path: Path = (
            repository_root / "fixtures/tasks/valid-direct-dependency.json"
        )
        document: TasksDocumentIndex = TasksDocumentIndex.from_json(
            document_path.read_bytes()
        )
        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(document.to_dict())
        )
        edges_value: SerializableValue = values["dependency_edges"]
        if type(edges_value) is not list:
            raise AssertionError("test edge inventory must be a list")
        duplicate: SerializableValue = copy.deepcopy(edges_value[0])
        if type(duplicate) is not dict:
            raise AssertionError("test edge must be a mapping")
        duplicate["rationale"] = "Different prose for the same endpoints."
        edges_value.append(duplicate)

        with pytest.raises(ValueError, match="endpoint pairs must be unique"):
            TasksDocumentIndex.from_dict(values)

    @pytest.mark.parametrize(
        "reference_kind",
        [
            pytest.param("source-binding", id="source-binding"),
            pytest.param("decomposition-endpoint", id="decomposition-endpoint"),
            pytest.param("dependency-endpoint", id="dependency-endpoint"),
        ],
    )
    def test__from_dict__rejects_unresolved_references(
        self,
        *,
        task_document: TasksDocumentIndex,
        reference_kind: str,
    ) -> None:
        """Reject every document-local reference that does not resolve.

        Parameters
        ----------
        task_document
            Representative valid Tasks document copied for one mutation.
        reference_kind
            Source, decomposition, or dependency reference partition.

        Notes
        -----
        Each case changes one local identity to ``missing-reference``. The
        relation-specific public error is the independent oracle; passing does
        not infer any external repository or workflow relationship.
        """

        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(task_document.to_dict())
        )
        expected_message: str
        if reference_kind == "source-binding":
            tasks_value: SerializableValue = values["tasks"]
            if type(tasks_value) is not list:
                raise AssertionError("test task inventory must be a list")
            task_value: SerializableValue = tasks_value[0]
            if type(task_value) is not dict:
                raise AssertionError("test task must be a mapping")
            bindings_value: SerializableValue = task_value["source_bindings"]
            if type(bindings_value) is not list:
                raise AssertionError("test bindings must be a list")
            binding_value: SerializableValue = bindings_value[0]
            if type(binding_value) is not dict:
                raise AssertionError("test binding must be a mapping")
            binding_value["source_id"] = "missing-reference"
            expected_message = "must resolve to source_materials"
        elif reference_kind == "decomposition-endpoint":
            edges_value: SerializableValue = values["decomposition_edges"]
            if type(edges_value) is not list:
                raise AssertionError("test edge inventory must be a list")
            edge_value: SerializableValue = edges_value[0]
            if type(edge_value) is not dict:
                raise AssertionError("test edge must be a mapping")
            edge_value["child_task_id"] = "missing-reference"
            expected_message = "decomposition endpoints must resolve"
        else:
            values["dependency_edges"] = [
                {
                    "prerequisite_task_id": "define-contract",
                    "prerequisite_output": "One contract.",
                    "dependent_task_id": "missing-reference",
                    "dependent_input": "Requirements.",
                    "rationale": "The dependent endpoint is missing.",
                }
            ]
            expected_message = "dependency endpoints must resolve"

        with pytest.raises(ValueError, match=expected_message):
            TasksDocumentIndex.from_dict(values)

    @pytest.mark.parametrize(
        "identity_kind",
        [
            pytest.param("source-id", id="source-id"),
            pytest.param("task-id", id="task-id"),
        ],
    )
    def test__from_dict__rejects_duplicate_document_identities(
        self,
        *,
        task_document: TasksDocumentIndex,
        identity_kind: str,
    ) -> None:
        """Reject duplicate source and task identities within one document.

        Parameters
        ----------
        task_document
            Representative valid Tasks document copied for one mutation.
        identity_kind
            Source or task identity inventory selected for duplication.

        Notes
        -----
        Exact repeated IDs are the independent negative oracle. The test does
        not prohibit repeated human-readable prose in distinct records.
        """

        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(task_document.to_dict())
        )
        if identity_kind == "source-id":
            sources_value: SerializableValue = values["source_materials"]
            if type(sources_value) is not list:
                raise AssertionError("test source inventory must be a list")
            sources_value.append(copy.deepcopy(sources_value[0]))
            expected_message: str = "task source_ids must be unique"
        else:
            tasks_value: SerializableValue = values["tasks"]
            if type(tasks_value) is not list:
                raise AssertionError("test task inventory must be a list")
            task_value: SerializableValue = tasks_value[2]
            if type(task_value) is not dict:
                raise AssertionError("test task must be a mapping")
            task_value["task_id"] = "define-contract"
            expected_message = "task_ids must be unique"

        with pytest.raises(ValueError, match=expected_message):
            TasksDocumentIndex.from_dict(values)

    def test__from_dict__rejects_dependency_without_declared_input(
        self,
        *,
        repository_root: Path,
    ) -> None:
        """Reject a dependency whose consumed input is absent downstream.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplying the shared dependency
            fixture.

        Notes
        -----
        The maintained prerequisite output remains valid while only the
        dependent input is changed. Rejection independently proves the second
        half of the direct output-to-input contract.
        """

        document_path: Path = (
            repository_root / "fixtures/tasks/valid-direct-dependency.json"
        )
        document: TasksDocumentIndex = TasksDocumentIndex.from_json(
            document_path.read_bytes()
        )
        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(document.to_dict())
        )
        edges_value: SerializableValue = values["dependency_edges"]
        if type(edges_value) is not list:
            raise AssertionError("test dependency inventory must be a list")
        edge_value: SerializableValue = edges_value[0]
        if type(edge_value) is not dict:
            raise AssertionError("test dependency must be a mapping")
        edge_value["dependent_input"] = "An undeclared input."

        with pytest.raises(ValueError, match="must match task inputs"):
            TasksDocumentIndex.from_dict(values)

    def test__from_dict__rejects_dependency_cycle(
        self,
        *,
        repository_root: Path,
    ) -> None:
        """Reject a cyclic direct prerequisite graph.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplying the shared dependency
            fixture.

        Notes
        -----
        The reverse edge uses already declared output and input statements so
        acyclicity is the only violated dependency invariant. The relation
        remains non-executable and non-temporal.
        """

        document_path: Path = (
            repository_root / "fixtures/tasks/valid-direct-dependency.json"
        )
        document: TasksDocumentIndex = TasksDocumentIndex.from_json(
            document_path.read_bytes()
        )
        values: dict[str, SerializableValue] = copy.deepcopy(
            dict(document.to_dict())
        )
        tasks_value: SerializableValue = values["tasks"]
        edges_value: SerializableValue = values["dependency_edges"]
        if type(tasks_value) is not list or type(edges_value) is not list:
            raise AssertionError("test inventories must be lists")
        prerequisite_value: SerializableValue = tasks_value[1]
        dependent_value: SerializableValue = tasks_value[2]
        if (
            type(prerequisite_value) is not dict
            or type(dependent_value) is not dict
        ):
            raise AssertionError("test tasks must be mappings")
        prerequisite_value["inputs"] = ["One implementation."]
        dependent_value["outputs"] = ["One implementation."]
        edges_value.append(
            {
                "prerequisite_task_id": "implement-contract",
                "prerequisite_output": "One implementation.",
                "dependent_task_id": "define-contract",
                "dependent_input": "One implementation.",
                "rationale": "A prohibited reverse prerequisite.",
            }
        )

        with pytest.raises(
            ValueError,
            match="dependency graph must be acyclic",
        ):
            TasksDocumentIndex.from_dict(values)

    def test__TaskSourceMaterial__rejects_byte_count_above_safe_integer(
        self,
    ) -> None:
        """Keep byte-count mappings exact in Python and TypeScript."""

        with pytest.raises(ValueError, match="safe integer"):
            TaskSourceMaterial(
                source_id="requirements",
                role="requirements_source",
                repository_path="requirements.txt",
                sha256="0" * 64,
                byte_count=9_007_199_254_740_992,
            )

    @pytest.fixture
    def task_document(self) -> TasksDocumentIndex:
        """Provide one valid compact semantic task document.

        Returns
        -------
        TasksDocumentIndex
            Rooted two-child semantic document with no prerequisites.
        """

        source_binding: list[SerializableValue] = []
        binding: dict[str, SerializableValue] = {
            "source_id": "requirements",
            "source_label": "REQ",
        }
        source_binding.append(binding)
        return TasksDocumentIndex.from_dict(
            {
                "$schema": (
                    "https://projectkoios.com/specs/json/tasks/schema/v0/"
                    "schema.json"
                ),
                "schema_version": 1,
                "document_id": "projectkoios.tasks.example",
                "document_version": "0.1.0",
                "status": "Draft",
                "title": "Example task document",
                "purpose": "Exercise semantic task invariants.",
                "source_materials": [
                    {
                        "source_id": "requirements",
                        "role": "requirements_source",
                        "repository_path": "AGENTS.md",
                        "sha256": "0" * 64,
                        "byte_count": 1,
                    }
                ],
                "tasks": [
                    {
                        "task_id": "deliver-example",
                        "title": "Deliver the example",
                        "objective": "Provide one composite verified outcome.",
                        "inputs": [],
                        "outputs": ["One complete example."],
                        "changes": ["Coordinate the bounded child tasks."],
                        "acceptance": ["Both child outcomes are present."],
                        "non_goals": ["Execution authority."],
                        "value": "clarity",
                        "estimated_size": "medium",
                        "source_bindings": source_binding,
                    },
                    {
                        "task_id": "define-contract",
                        "title": "Define the contract",
                        "objective": "Define the example contract.",
                        "inputs": ["Requirements."],
                        "outputs": ["One contract."],
                        "changes": ["Write the contract."],
                        "acceptance": ["The contract is complete."],
                        "non_goals": ["Runtime execution."],
                        "value": "clarity",
                        "estimated_size": "small",
                        "source_bindings": source_binding,
                    },
                    {
                        "task_id": "verify-contract",
                        "title": "Verify the contract",
                        "objective": "Verify the example contract.",
                        "inputs": ["Requirements."],
                        "outputs": ["Verification evidence."],
                        "changes": ["Add bounded evidence."],
                        "acceptance": ["The evidence passes."],
                        "non_goals": ["Lifecycle promotion."],
                        "value": "integrity",
                        "estimated_size": "small",
                        "source_bindings": source_binding,
                    },
                ],
                "decomposition_edges": [
                    {
                        "parent_task_id": "deliver-example",
                        "child_task_id": "define-contract",
                        "contribution": "Defines the bounded outcome.",
                    },
                    {
                        "parent_task_id": "deliver-example",
                        "child_task_id": "verify-contract",
                        "contribution": "Verifies the bounded outcome.",
                    },
                ],
                "dependency_edges": [],
            }
        )
