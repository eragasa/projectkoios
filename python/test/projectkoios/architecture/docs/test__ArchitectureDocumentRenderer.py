"""Contracts for configured architecture-document rendering."""

from __future__ import annotations

from pathlib import Path

from projectkoios.architecture.docs.renderer import ArchitectureDocumentRenderer
from projectkoios.architecture.docs.validator import (
    ArchitectureDocumentValidator,
)
from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentFamilyConfiguration,
    DocumentFamilyName,
)


class TestArchitectureDocumentRenderer:
    """Own configured architecture Markdown rendering evidence."""

    def test__validated_rendering__matches_every_declared_output(
        self,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Verify every Architecture source matches its configured output.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.
        document_family_configuration
            Validated family configuration supplying schema and path rules.

        Notes
        -----
        The configured source inventory is the independent oracle. Passing
        establishes byte-current architecture mirrors, not architecture
        acceptance or implementation completeness.
        """

        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.ARCHITECTURE
        )
        source_paths: tuple[Path, ...] = family.source_paths(
            repository_root=repository_root
        )
        assert source_paths

        for source_path in source_paths:
            validator: ArchitectureDocumentValidator = (
                ArchitectureDocumentValidator(
                    repository_root=repository_root,
                    family=family,
                    source_path=source_path,
                )
            )
            renderer: ArchitectureDocumentRenderer = (
                ArchitectureDocumentRenderer(
                    repository_root=repository_root,
                    validator=validator,
                )
            )
            output_path: Path
            rendered: bytes
            output_path, rendered = renderer.validated_rendering()

            assert output_path.read_bytes() == rendered, source_path
