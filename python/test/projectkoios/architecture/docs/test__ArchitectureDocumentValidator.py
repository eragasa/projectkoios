"""Contracts for configured architecture-document validation."""

from __future__ import annotations

from pathlib import Path

import pytest
from projectkoios.architecture.docs.validator import (
    ArchitectureDocumentValidator,
    ValidatedArchitectureDocument,
)
from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentFamilyConfiguration,
    DocumentFamilyName,
)


class TestArchitectureDocumentValidator:
    """Own configured family, evidence, and strict parsing validation."""

    def test__validate__retains_source_bytes_and_context(
        self,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Correlate exact authoritative bytes with derived output metadata.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.
        document_family_configuration
            Validated family configuration supplying Architecture boundaries.

        Notes
        -----
        The checked-in Project Koios root source is the independent oracle for
        source-byte retention and source-to-output path mirroring.
        """

        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.ARCHITECTURE
        )
        source_path: Path = (
            repository_root
            / "specs/json/architecture/projectkoios/index.json"
        )
        validator: ArchitectureDocumentValidator = (
            ArchitectureDocumentValidator(
                repository_root=repository_root,
                family=family,
                source_path=source_path,
            )
        )

        validated: ValidatedArchitectureDocument = validator.validate()

        assert validated.source_bytes == source_path.read_bytes()
        assert validated.document.architecture_id == (
            "projectkoios.architecture"
        )
        assert validated.context.output_path == (
            "docs/architecture/projectkoios/index.md"
        )

    def test__construction__rejects_non_architecture_family(
        self,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Reject a configured family with the wrong semantic document type.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.
        document_family_configuration
            Validated configuration supplying the deliberately wrong family.

        Notes
        -----
        The Policy family is valid configuration but invalid for this action,
        isolating family-type rejection as the oracle.
        """

        policy_family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.POLICY
        )

        with pytest.raises(ValueError, match="architecture document type"):
            ArchitectureDocumentValidator(
                repository_root=repository_root,
                family=policy_family,
                source_path=(
                    repository_root / "specs/json/policy/python/code.json"
                ),
            )

    def test__validate__rejects_duplicate_json_members(
        self,
        tmp_path: Path,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Reject duplicate members through the Architecture family boundary.

        Parameters
        ----------
        tmp_path
            Isolated pytest directory for malformed authoritative input.
        repository_root
            Canonical active-checkout root supplying the pinned schema.
        document_family_configuration
            Validated configuration supplying Architecture-relative paths.

        Notes
        -----
        Duplicate identity members fail during strict JSON loading before
        schema or renderer behavior can obscure the malformed source.
        """

        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.ARCHITECTURE
        )
        schema_source: Path = repository_root / str(family.schema_path)
        schema_target: Path = tmp_path / str(family.schema_path)
        schema_target.parent.mkdir(parents=True)
        schema_target.write_bytes(schema_source.read_bytes())
        source_path: Path = (
            tmp_path / str(family.source_root) / "duplicate.json"
        )
        source_path.parent.mkdir(parents=True, exist_ok=True)
        source_path.write_text(
            '{"architecture_id":"first","architecture_id":"second"}'
        )
        validator: ArchitectureDocumentValidator = (
            ArchitectureDocumentValidator(
                repository_root=tmp_path,
                family=family,
                source_path=source_path,
            )
        )

        with pytest.raises(ValueError, match="duplicate JSON member"):
            validator.validate()
