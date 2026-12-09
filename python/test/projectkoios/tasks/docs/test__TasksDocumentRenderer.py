"""Contracts for configured deterministic task-document rendering."""

from __future__ import annotations

from pathlib import Path

from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentFamilyConfiguration,
    DocumentFamilyName,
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
