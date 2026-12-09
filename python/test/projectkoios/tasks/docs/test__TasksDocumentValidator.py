"""Contracts for configured strict task-document validation."""

from __future__ import annotations

from pathlib import Path, PurePosixPath

import pytest
from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentFamilyConfiguration,
    DocumentFamilyName,
    DocumentType,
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
        the validated inputs. A byte-count mismatch is therefore the
        independent negative oracle.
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

    def test__validate__accepts_shared_source_evidence_fixture(
        self,
        repository_root: Path,
    ) -> None:
        """Validate the exact fixture used by Python and TypeScript."""

        family = DocumentFamily(
            name=DocumentFamilyName.TASKS,
            document_type=DocumentType.TASKS,
            source_root=PurePosixPath("fixtures/tasks/source-evidence"),
            output_root=PurePosixPath("build/tasks-fixtures"),
            schema_path=PurePosixPath(
                "specs/json/tasks/schema/v0/schema.json"
            ),
        )
        source_path = (
            repository_root / "fixtures/tasks/source-evidence/valid.json"
        )
        validator = TasksDocumentValidator(
            repository_root=repository_root,
            family=family,
            source_path=source_path,
        )

        validated = validator.validate()

        assert validated.document.document_id == (
            "projectkoios.tasks.source-evidence-fixture"
        )
        assert validated.source_bytes == source_path.read_bytes()

    def test__validate__rejects_equal_length_source_digest_change(
        self,
        tmp_path: Path,
        repository_root: Path,
    ) -> None:
        """Reject changed source bytes even when their length is unchanged."""

        relative_paths: tuple[str, ...] = (
            "specs/json/tasks/schema/v0/schema.json",
            "fixtures/tasks/source-evidence/valid.json",
            "fixtures/tasks/source-evidence/requirements.txt",
        )
        for relative_path in relative_paths:
            source_path = repository_root / relative_path
            target_path = tmp_path / relative_path
            target_path.parent.mkdir(parents=True, exist_ok=True)
            target_path.write_bytes(source_path.read_bytes())
        requirement_path = (
            tmp_path / "fixtures/tasks/source-evidence/requirements.txt"
        )
        requirement_bytes = bytearray(requirement_path.read_bytes())
        requirement_bytes[0] = 65 if requirement_bytes[0] != 65 else 66
        requirement_path.write_bytes(requirement_bytes)
        family = DocumentFamily(
            name=DocumentFamilyName.TASKS,
            document_type=DocumentType.TASKS,
            source_root=PurePosixPath("fixtures/tasks/source-evidence"),
            output_root=PurePosixPath("build/tasks-fixtures"),
            schema_path=PurePosixPath(
                "specs/json/tasks/schema/v0/schema.json"
            ),
        )
        validator = TasksDocumentValidator(
            repository_root=tmp_path,
            family=family,
            source_path=(
                tmp_path / "fixtures/tasks/source-evidence/valid.json"
            ),
        )

        with pytest.raises(ValueError, match="sha256 does not match"):
            validator.validate()

    def test__validate__rejects_shared_duplicate_member_fixture(
        self,
        repository_root: Path,
    ) -> None:
        """Reject duplicate JSON members before schema reconstruction."""

        family = DocumentFamily(
            name=DocumentFamilyName.TASKS,
            document_type=DocumentType.TASKS,
            source_root=PurePosixPath("fixtures/tasks"),
            output_root=PurePosixPath("build/tasks-fixtures"),
            schema_path=PurePosixPath(
                "specs/json/tasks/schema/v0/schema.json"
            ),
        )
        validator = TasksDocumentValidator(
            repository_root=repository_root,
            family=family,
            source_path=(
                repository_root / "fixtures/tasks/duplicate-member.json"
            ),
        )

        with pytest.raises(ValueError, match="duplicate JSON member"):
            validator.validate()
