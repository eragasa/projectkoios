"""Shared pytest configuration for repository-owned tests."""

from __future__ import annotations

from pathlib import Path

import pytest
from projectkoios.docs.configuration import DocumentFamilyConfiguration
from projectkoios.docs.validator import (
    JsonDocumentValidator,
    ValidatedJsonDocument,
)


@pytest.fixture(scope="session")
def repository_root(pytestconfig: pytest.Config) -> Path:
    """Return pytest's canonical root for the active checkout.

    Parameters
    ----------
    pytestconfig
        Active pytest configuration whose ``rootpath`` is selected from the
        current checkout rather than a presumed clone or worktree location.

    Returns
    -------
    Path
        Canonical root directory for repository-relative test paths.
    """

    return pytestconfig.rootpath


@pytest.fixture(scope="session")
def document_family_configuration(
    repository_root: Path,
) -> DocumentFamilyConfiguration:
    """Return the validated document-family configuration.

    Parameters
    ----------
    repository_root
        Canonical active-checkout root supplied by pytest configuration.

    Returns
    -------
    DocumentFamilyConfiguration
        Immutable configured family inventory used by renderer tests.
    """

    validator: JsonDocumentValidator = JsonDocumentValidator(
        schema_path=(
            repository_root
            / "specs/json/document-families/schema/v0/schema.json"
        ),
        source_path=(
            repository_root / "specs/json/document-families/configuration.json"
        ),
    )
    validated: ValidatedJsonDocument = validator.validate()
    return DocumentFamilyConfiguration.from_mapping(values=validated.values)
