"""Conformance gaps for Task-family intrinsic record invariants.

This artifact-owned module adds routine software-verification coverage only for
intrinsic Python Task-family behavior not already proved by the maintained
shared document fixtures. It does not define workflow, migration, release, or
TypeScript specialization semantics.
"""

from __future__ import annotations

from collections.abc import Mapping

import pytest
from projectkoios.serialization.typed_values import SerializableValue
from projectkoios.tasks import ArchitectureTask, ImplementationTask, Task
from projectkoios.tasks.docs.index import (
    DevelopmentTask,
    TaskDecompositionEdge,
    TaskDependencyEdge,
    TaskSourceBinding,
    TaskSourceMaterial,
)


class TestTaskFamilyConformance:
    """Own bounded intrinsic conformance for the Python Task family.

    The tests use exact public mappings and constructors as their boundaries.
    They close demonstrated negative-case gaps without adding production
    semantics, a second schema, or cross-language specialization authority.
    """

    @pytest.mark.parametrize(
        ("field", "value", "expected_exception", "expected_message"),
        [
            pytest.param(
                "title",
                "",
                TypeError,
                "task title must be a nonempty string",
                id="empty-scalar-text",
            ),
            pytest.param(
                "inputs",
                "not-a-list",
                TypeError,
                "task inputs must be a list",
                id="wrong-statement-container",
            ),
            pytest.param(
                "outputs",
                [""],
                TypeError,
                "task outputs values must be nonempty strings",
                id="empty-statement",
            ),
            pytest.param(
                "acceptance",
                ["same", "same"],
                ValueError,
                "task acceptance values must be unique",
                id="duplicate-statement",
            ),
            pytest.param(
                "non_goals",
                [],
                ValueError,
                "task non_goals must be nonempty",
                id="empty-non-goals",
            ),
        ],
    )
    def test__Task__rejects_intrinsic_invalid_partitions(
        self,
        *,
        field: str,
        value: SerializableValue,
        expected_exception: type[Exception],
        expected_message: str,
    ) -> None:
        """Reject each distinct generic field-validation partition.

        Parameters
        ----------
        field
            Generic mapping field changed from the valid public example.
        value
            Exact invalid serializable replacement.
        expected_exception
            Public failure category required by the record contract.
        expected_message
            Stable diagnostic fragment identifying the violated invariant.

        Notes
        -----
        The fixed valid mapping is independent of the implementation helpers.
        Each case changes one partition and requires the exact public failure;
        passing does not establish schema migration or execution behavior.
        """

        values: dict[str, SerializableValue] = dict(
            self._generic_mapping()
        )
        values[field] = value

        with pytest.raises(expected_exception, match=expected_message):
            Task.from_mapping(values=values)

    @pytest.mark.parametrize(
        ("field", "value", "expected_message"),
        [
            pytest.param(
                "changes",
                ["same", "same"],
                "task changes values must be unique",
                id="duplicate-change",
            ),
            pytest.param(
                "value",
                "value-1",
                "task value must not be an opaque sequence counter",
                id="opaque-value",
            ),
            pytest.param(
                "estimated_size",
                "tiny",
                "estimated_size is invalid",
                id="unsupported-estimate",
            ),
            pytest.param(
                "source_bindings",
                [],
                "task source_bindings must be nonempty",
                id="empty-source-bindings",
            ),
            pytest.param(
                "source_bindings",
                [
                    {
                        "source_id": "requirements",
                        "source_label": "Requirement",
                    },
                    {
                        "source_id": "requirements",
                        "source_label": "Requirement",
                    },
                ],
                "task source_bindings must be unique",
                id="duplicate-source-binding",
            ),
        ],
    )
    def test__DevelopmentTask__rejects_intrinsic_invalid_partitions(
        self,
        *,
        field: str,
        value: SerializableValue,
        expected_message: str,
    ) -> None:
        """Reject each distinct development-only semantic partition.

        Parameters
        ----------
        field
            DevelopmentTask mapping field changed from the valid fixture.
        value
            Exact invalid serializable replacement.
        expected_message
            Stable diagnostic fragment identifying the violated invariant.

        Notes
        -----
        The generic Task partitions are owned by the preceding test. These
        cases isolate only changes, value, estimate, and provenance-binding
        invariants and do not expand the historical wire mapping.
        """

        values: dict[str, SerializableValue] = dict(
            self._development_mapping()
        )
        values[field] = value

        with pytest.raises(ValueError, match=expected_message):
            DevelopmentTask.from_mapping(values=values)

    @pytest.mark.parametrize(
        "task_type",
        [
            pytest.param(ArchitectureTask, id="architecture-task"),
            pytest.param(ImplementationTask, id="implementation-task"),
        ],
    )
    def test__specialization_mapping__rejects_unsupported_shape(
        self,
        *,
        task_type: type[ArchitectureTask] | type[ImplementationTask],
    ) -> None:
        """Reject a specialization-only discriminator or field.

        Parameters
        ----------
        task_type
            Python-owned zero-additional-field specialization under test.

        Notes
        -----
        Exact DevelopmentTask mapping is the independent compatibility oracle.
        Rejection proves class identity adds no wire semantics; it does not
        require or authorize matching TypeScript classes.
        """

        values: dict[str, SerializableValue] = dict(
            self._development_mapping()
        )
        values["specialization"] = task_type.__name__

        with pytest.raises(
            ValueError,
            match="development task fields must be exact",
        ):
            task_type.from_mapping(values=values)

    def test__TaskSourceMaterial__rejects_unsupported_role(self) -> None:
        """Reject a source material that is not requirements evidence.

        Notes
        -----
        The closed ``requirements_source`` role is the independent record
        contract. Repository containment and exact bytes remain separately
        validator-owned behavior.
        """

        with pytest.raises(ValueError, match="requirements_source"):
            TaskSourceMaterial(
                source_id="requirements",
                role="reference",
                repository_path="requirements.txt",
                sha256="0" * 64,
                byte_count=0,
            )

    def test__TaskSourceMaterial__rejects_malformed_digest(self) -> None:
        """Reject a source digest outside lowercase SHA-256 syntax.

        Notes
        -----
        Sixty-four uppercase non-hexadecimal characters isolate the digest
        syntax invariant without changing the source role, path, or count.
        """

        with pytest.raises(ValueError, match="lowercase hexadecimal"):
            TaskSourceMaterial(
                source_id="requirements",
                role="requirements_source",
                repository_path="requirements.txt",
                sha256="G" * 64,
                byte_count=0,
            )

    def test__TaskSourceMaterial__rejects_negative_byte_count(self) -> None:
        """Reject a negative exact-byte count.

        Notes
        -----
        Negative one is independently outside the nonnegative safe-integer
        contract while every other source-material value remains valid.
        """

        with pytest.raises(ValueError, match="nonnegative safe integer"):
            TaskSourceMaterial(
                source_id="requirements",
                role="requirements_source",
                repository_path="requirements.txt",
                sha256="0" * 64,
                byte_count=-1,
            )

    def test__TaskSourceBinding__rejects_empty_label(self) -> None:
        """Reject an empty human-readable source-binding label.

        Notes
        -----
        The semantic source identity remains valid so the exact nonempty label
        requirement is the only violated binding invariant.
        """

        with pytest.raises(TypeError, match="source_label"):
            TaskSourceBinding(
                source_id="requirements",
                source_label="",
            )

    @pytest.mark.parametrize(
        ("edge_type", "values", "expected_message"),
        [
            pytest.param(
                TaskDecompositionEdge,
                {
                    "parent_task_id": "same-task",
                    "child_task_id": "same-task",
                    "contribution": "Self contribution.",
                },
                "decomposition edge must not be a self-edge",
                id="decomposition-self-edge",
            ),
            pytest.param(
                TaskDependencyEdge,
                {
                    "prerequisite_task_id": "same-task",
                    "prerequisite_output": "One output.",
                    "dependent_task_id": "same-task",
                    "dependent_input": "One output.",
                    "rationale": "Self dependency.",
                },
                "dependency edge must not be a self-edge",
                id="dependency-self-edge",
            ),
        ],
    )
    def test__graph_edge_records__reject_self_edges(
        self,
        *,
        edge_type: type[TaskDecompositionEdge] | type[TaskDependencyEdge],
        values: Mapping[str, SerializableValue],
        expected_message: str,
    ) -> None:
        """Reject reflexive relations before document graph validation.

        Parameters
        ----------
        edge_type
            Public edge record reconstructed from the exact mapping.
        values
            Complete edge mapping with equal source and target identities.
        expected_message
            Relation-specific stable diagnostic fragment.

        Notes
        -----
        Endpoint equality is the independent structural oracle. The cases do
        not assign temporal, workflow, or execution meaning to either graph.
        """

        with pytest.raises(ValueError, match=expected_message):
            edge_type.from_mapping(values=values)

    def _generic_mapping(self) -> Mapping[str, SerializableValue]:
        """Return one valid exact generic Task mapping for this test owner.

        Returns
        -------
        Mapping[str, SerializableValue]
            Independently specified valid generic Task values.
        """

        return {
            "task_id": "define-task-contract",
            "title": "Define the Task contract",
            "objective": "Keep demonstrated generic semantics.",
            "inputs": ["Current evidence."],
            "outputs": ["Reviewed contract."],
            "acceptance": ["The mapping is deterministic."],
            "non_goals": ["Add execution semantics."],
        }

    def _development_mapping(self) -> Mapping[str, SerializableValue]:
        """Return one valid exact DevelopmentTask mapping for this owner.

        Returns
        -------
        Mapping[str, SerializableValue]
            Independently specified valid combined DevelopmentTask values.
        """

        values: dict[str, SerializableValue] = dict(self._generic_mapping())
        values.update(
            {
                "changes": ["Implement the reviewed contract."],
                "value": "task-contract",
                "estimated_size": "small",
                "source_bindings": [
                    {
                        "source_id": "requirements",
                        "source_label": "Requirement",
                    }
                ],
            }
        )
        return values
