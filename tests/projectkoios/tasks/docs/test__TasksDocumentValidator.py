"""Contracts for configured strict task-document validation."""

from __future__ import annotations

from pathlib import Path

import pytest
from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentFamilyConfiguration,
    DocumentFamilyName,
)
from projectkoios.tasks.docs.validator import TasksDocumentValidator


class TestTasksDocumentValidator:
    """Own configured task source and requirements-evidence validation."""

    def test__validate__accepts_authoritative_task_document(
        self,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Validate the maintained task document through the public boundary.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.
        document_family_configuration
            Validated family configuration supplying task paths and schema.

        Notes
        -----
        The maintained source and exact requirements hashes are the oracle.
        Passing establishes current structural and semantic validity only.
        """

        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.TASKS
        )
        validator: TasksDocumentValidator = TasksDocumentValidator(
            repository_root=repository_root,
            family=family,
            source_path=(
                repository_root / "specs/json/tasks/document-family.json"
            ),
        )

        validated = validator.validate()

        assert validated.document.document_id == (
            "projectkoios.tasks.document-family"
        )

    def test__validate__rejects_changed_requirements_source(
        self,
        tmp_path: Path,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Reject a source whose bytes no longer match declared evidence.

        Parameters
        ----------
        tmp_path
            Isolated checkout-shaped directory for controlled source mutation.
        repository_root
            Canonical checkout providing the maintained source bytes.
        document_family_configuration
            Validated family configuration supplying task paths and schema.

        Notes
        -----
        Only the authoritative Python testing policy is changed after copying
        the validated inputs. A digest mismatch is therefore the independent
        negative oracle.
        """

        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.TASKS
        )
        relative_paths: tuple[str, ...] = (
            "specs/json/policy/python/code.json",
            "specs/json/policy/python/testing.json",
            "specs/json/architecture/projectkoios/index.json",
            "specs/json/document-families/configuration.json",
            "specs/json/tasks/schema/v0/schema.json",
            "specs/json/tasks/document-family.json",
        )
        for relative_path in relative_paths:
            source_path: Path = repository_root / relative_path
            target_path: Path = tmp_path / relative_path
            target_path.parent.mkdir(parents=True, exist_ok=True)
            target_path.write_bytes(source_path.read_bytes())
        testing_policy_path: Path = (
            tmp_path / "specs/json/policy/python/testing.json"
        )
        testing_policy_path.write_text("changed requirements\n")
        validator: TasksDocumentValidator = TasksDocumentValidator(
            repository_root=tmp_path,
            family=family,
            source_path=tmp_path / "specs/json/tasks/document-family.json",
        )

        with pytest.raises(ValueError, match="byte_count does not match"):
            validator.validate()
