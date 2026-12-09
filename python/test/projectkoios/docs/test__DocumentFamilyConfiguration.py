"""Contracts for configured authoritative document families."""

from __future__ import annotations

from pathlib import Path

import pytest
from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentFamilyConfiguration,
    DocumentFamilyName,
    DocumentRenderingContext,
    DocumentType,
)


class TestDocumentFamilyConfiguration:
    """Own family lookup, discovery, and path-derivation evidence."""

    def test__require__returns_all_named_families(
        self,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Resolve each full family name from the validated configuration.

        Parameters
        ----------
        document_family_configuration
            Validated repository configuration supplied by the shared fixture.

        Notes
        -----
        Exact enum lookup is the oracle. Passing establishes the configured
        family inventory, not validity of every family document.
        """

        names: tuple[DocumentFamilyName, ...] = tuple(
            family.name
            for family in document_family_configuration.families
        )

        assert names == (
            DocumentFamilyName.ARCHITECTURE,
            DocumentFamilyName.POLICY,
            DocumentFamilyName.TASKS,
        )
        for name in names:
            family: DocumentFamily = document_family_configuration.require(
                name=name
            )
            assert family.name is name
        tasks_family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.TASKS
        )
        assert tasks_family.document_type is DocumentType.TASKS
        assert tasks_family.schema_path.as_posix() == (
            "specs/json/tasks/schema/v0/schema.json"
        )

    def test__rendering_context__mirrors_nested_source_path(
        self,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Derive output and command without assuming a clone location.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.
        document_family_configuration
            Validated repository configuration supplying family path roots.

        Notes
        -----
        The nested Python code-policy source demonstrates the public mapping
        used by renderers. The expected repository-relative paths are the
        independent oracle; no ``~/repos`` location participates.
        """

        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.POLICY
        )
        source_path: Path = (
            repository_root / "specs/json/policy/python/code.json"
        )
        context: DocumentRenderingContext = family.rendering_context(
            repository_root=repository_root,
            source_path=source_path,
        )

        assert context.source_path == "specs/json/policy/python/code.json"
        assert context.output_path == "docs/policy/python/code.md"
        assert context.render_command == (
            "python3.14 -m tools.render_documents --family Policy "
            "--source specs/json/policy/python/code.json --write"
        )

    def test__source_paths__exclude_the_family_schema_tree(
        self,
        *,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Discover authoritative documents without treating schemas as docs.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.
        document_family_configuration
            Validated repository configuration supplying discovery roots.

        Notes
        -----
        The configured Tasks schema and generated DevelopmentTask schema are
        independent exclusion oracles within one schema subtree. Passing
        establishes deterministic source discovery for the current checkout;
        it does not validate either schema's contents.
        """

        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.TASKS
        )
        source_paths: tuple[Path, ...] = family.source_paths(
            repository_root=repository_root
        )
        schema_path: Path = repository_root / str(family.schema_path)
        generated_schema_path: Path = (
            repository_root
            / "specs/json/tasks/schema/development-task/v1/schema.json"
        )

        assert source_paths
        assert schema_path not in source_paths
        assert generated_schema_path not in source_paths
        assert all(path.suffix == ".json" for path in source_paths)

    def test__rendering_context__rejects_family_schema_tree(
        self,
        *,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Reject direct rendering of any schema-tree artifact.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.
        document_family_configuration
            Validated repository configuration supplying family path roots.

        The generated DevelopmentTask schema is a real nested schema artifact.
        ValueError is the public containment boundary. Passing does not prove
        schema generation or Draft 2020-12 validity.
        """

        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.TASKS
        )
        generated_schema_path: Path = (
            repository_root
            / "specs/json/tasks/schema/development-task/v1/schema.json"
        )

        with pytest.raises(
            ValueError,
            match="document source must not be in the family schema tree",
        ):
            family.rendering_context(
                repository_root=repository_root,
                source_path=generated_schema_path,
            )
