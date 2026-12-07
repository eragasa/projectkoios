"""Regression contracts for the versioned DevelopmentTask baseline.

These routine software-verification tests own the bounded pre-specialization
Python wire, rendering, schema, and import guarantees. They do not authorize a
schema migration, package release, publication, or consumer acceptance.
"""

from __future__ import annotations

import hashlib
from collections.abc import Mapping
from pathlib import Path

import jsonschema  # type: ignore[import-untyped]
import projectkoios.tasks as task_api
from projectkoios.serialization.mapping_json import (
    TypedJsonMappingDeserializer,
)
from projectkoios.serialization.typed_values import SerializableValue
from projectkoios.tasks import DevelopmentTask as PublicDevelopmentTask
from projectkoios.tasks.base import Task
from projectkoios.tasks.docs.index import DevelopmentTask, TasksDocumentIndex
from projectkoios.tasks.specializations import (
    ArchitectureTask,
    ImplementationTask,
)


class TestTaskCompatibility:
    """Own the combined DevelopmentTask compatibility contract at version 0.

    The tests exercise the supported Python import, mapping, schema,
    reconstruction, canonical JSON, and renderer boundaries used by current
    consumers. They demonstrate exact continued usage against independently
    recorded baseline fingerprints without making test prose authoritative or
    granting migration, release, publication, or consumer-acceptance status.
    """

    def test__package_facade__exports_canonical_task_family(
        self,
    ) -> None:
        """Expose exactly the reviewed canonical Python Task-family classes.

        The defining-module classes and explicit ``__all__`` inventory are the
        independent package-facade oracle. Exact identity proves that the root
        facade neither wraps nor duplicates domain semantics. Passing does not
        create TypeScript specialization exports or package-release authority.
        """

        assert task_api.__all__ == [
            "ArchitectureTask",
            "DevelopmentTask",
            "ImplementationTask",
            "Task",
        ]
        assert task_api.Task is Task
        assert task_api.DevelopmentTask is DevelopmentTask
        assert task_api.ArchitectureTask is ArchitectureTask
        assert task_api.ImplementationTask is ImplementationTask

    def test__development_task__preserves_combined_mapping_and_imports(
        self,
    ) -> None:
        """Preserve the historical import and exact combined task mapping.

        The fixed mapping is the independently recorded pre-specialization
        contract. Exact equality and field order establish that introducing
        the generic and specialized Python classes did not alter the supported
        DevelopmentTask wire surface. This test does not require TypeScript to
        acquire the new Python class identities.
        """

        values: dict[str, SerializableValue] = {
            "task_id": "deliver-feature",
            "title": "Deliver the feature",
            "objective": "Provide one composite verified outcome.",
            "inputs": [],
            "outputs": ["One complete feature."],
            "changes": ["Coordinate the bounded child tasks."],
            "acceptance": ["Every child contribution is present."],
            "non_goals": ["Execution authority."],
            "value": "clarity",
            "estimated_size": "medium",
            "source_bindings": [
                {
                    "source_id": "requirements",
                    "source_label": "Composite requirement",
                }
            ],
        }

        task: DevelopmentTask = DevelopmentTask.from_mapping(values=values)
        mapping: Mapping[str, SerializableValue] = task.to_mapping()

        assert PublicDevelopmentTask is DevelopmentTask
        assert tuple(mapping) == (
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
        )
        assert mapping == values

    def test__wire_and_rendering__match_prefamily_fingerprints(
        self,
        repository_root: Path,
    ) -> None:
        """Match schema, fixture, canonical wire, and renderer baseline bytes.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.

        Notes
        -----
        The exact lengths and SHA-256 values were established from mothership
        revision ``47985138029deab550a91868487af3efbf24b04f`` before Task
        specializations were introduced.
        Schema validation, semantic reconstruction, canonical serialization,
        and rendering remain distinct operations even though this bounded
        integration test correlates their exact compatibility fingerprints.
        """

        schema_path: Path = (
            repository_root / "specs/json/tasks/schema/v0/schema.json"
        )
        fixture_path: Path = (
            repository_root / "fixtures/tasks/valid-direct-dependency.json"
        )
        schema_bytes: bytes = schema_path.read_bytes()
        fixture_bytes: bytes = fixture_path.read_bytes()
        deserializer: TypedJsonMappingDeserializer = (
            TypedJsonMappingDeserializer()
        )
        schema_values: Mapping[str, SerializableValue] = (
            deserializer.deserialize(schema_bytes)
        )
        fixture_values: Mapping[str, SerializableValue] = (
            deserializer.deserialize(fixture_bytes)
        )

        jsonschema.Draft202012Validator(dict(schema_values)).validate(
            dict(fixture_values)
        )
        document: TasksDocumentIndex = TasksDocumentIndex.from_json(
            fixture_bytes
        )
        canonical_json: bytes = document.to_json()
        markdown: bytes = document.to_md().encode()
        latex: bytes = document.to_tex().encode()

        assert len(schema_bytes) == 6891
        assert hashlib.sha256(schema_bytes).hexdigest() == (
            "395241e4dcf85f8d8fe1329d38046dddc8c1710991832f1a2f39652e1bf3c2a8"
        )
        assert len(fixture_bytes) == 3213
        assert hashlib.sha256(fixture_bytes).hexdigest() == (
            "f32bcf3b0dfa6ef4b507a66c9c35f51bed280c156209035db8c30f95fa71c3ef"
        )
        assert len(canonical_json) == 3213
        assert hashlib.sha256(canonical_json).hexdigest() == (
            "9015c1abf17071c925d18063d3316a50cb7a86caa1eadcf5d86176213cccb2c9"
        )
        assert len(markdown) == 2445
        assert hashlib.sha256(markdown).hexdigest() == (
            "30283844e091fa074bf43b6fbc59f3c0b55d106dc68b117cf9907beea8f33fa6"
        )
        assert len(latex) == 3336
        assert hashlib.sha256(latex).hexdigest() == (
            "dad3608fc9c4bead64a95f96d6907a5abdc2489a2496aa16c62f1c67b60fffff"
        )
