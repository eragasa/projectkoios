"""Contracts for configured deterministic task-document rendering."""

from __future__ import annotations

from pathlib import Path, PurePosixPath

import pytest
from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentFamilyConfiguration,
    DocumentFamilyName,
    DocumentType,
)
from projectkoios.tasks.docs.renderer import TasksDocumentRenderer
from projectkoios.tasks.docs.validator import TasksDocumentValidator


class TestTasksDocumentRenderer:
    """Own generated Tasks-family Markdown evidence."""

    def test__validated_rendering__matches_every_task_output(
        self,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Verify every task source matches its configured output.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.
        document_family_configuration
            Validated family configuration supplying task paths and schema.

        Notes
        -----
        The configured source inventory is the independent oracle. Passing
        establishes deterministic rendering, not task authorization or task
        completion.
        """

        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.TASKS
        )
        source_paths: tuple[Path, ...] = family.source_paths(
            repository_root=repository_root
        )
        assert source_paths

        for source_path in source_paths:
            validator: TasksDocumentValidator = TasksDocumentValidator(
                repository_root=repository_root,
                family=family,
                source_path=source_path,
            )
            renderer: TasksDocumentRenderer = TasksDocumentRenderer(
                repository_root=repository_root,
                validator=validator,
            )
            output_path: Path
            rendered: bytes
            output_path, rendered = renderer.validated_rendering()

            assert output_path.read_bytes() == rendered, source_path

    def test__validated_rendering__rejects_output_outside_tasks_root(
        self,
        *,
        repository_root: Path,
    ) -> None:
        """Reject a configured output that escapes ``docs/tasks``.

        Parameters
        ----------
        repository_root
            Canonical active checkout supplying the shared valid source fixture.

        Notes
        -----
        The source and source-evidence bytes are valid; only the configured
        output root is outside the Task renderer's owned tree. Rejection proves
        containment without writing any output.
        """

        family: DocumentFamily = DocumentFamily(
            name=DocumentFamilyName.TASKS,
            document_type=DocumentType.TASKS,
            source_root=PurePosixPath("fixtures/tasks/source-evidence"),
            output_root=PurePosixPath("build/tasks-fixtures"),
            schema_path=PurePosixPath(
                "specs/json/tasks/schema/v0/schema.json"
            ),
        )
        validator: TasksDocumentValidator = TasksDocumentValidator(
            repository_root=repository_root,
            family=family,
            source_path=(
                repository_root / "fixtures/tasks/source-evidence/valid.json"
            ),
        )
        renderer: TasksDocumentRenderer = TasksDocumentRenderer(
            repository_root=repository_root,
            validator=validator,
        )

        with pytest.raises(
            ValueError,
            match="output_path must remain under docs/tasks",
        ):
            renderer.validated_rendering()
