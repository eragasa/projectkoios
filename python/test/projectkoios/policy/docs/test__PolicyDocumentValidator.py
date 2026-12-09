"""Contracts for configured strict policy-document validation."""

from __future__ import annotations

from pathlib import Path

import pytest
from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentFamilyConfiguration,
    DocumentFamilyName,
)
from projectkoios.policy.docs.collection import PolicyDocumentCollection
from projectkoios.policy.docs.validator import (
    PolicyDocumentValidator,
    ValidatedPolicyDocument,
)


class TestPolicyDocumentValidator:
    """Own strict configured source-validation evidence."""

    def test__validate__resolves_configured_policy_hierarchy(
        self,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Resolve the authoritative root collection and every leaf policy.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.
        document_family_configuration
            Validated family configuration supplying Policy roots and schema.

        Notes
        -----
        Exact collection identities and depth-first policy IDs are the oracle.
        Passing establishes explicit hierarchy resolution rather than ordering
        inferred from source paths.
        """

        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.POLICY
        )
        validator: PolicyDocumentValidator = PolicyDocumentValidator(
            repository_root=repository_root,
            family=family,
            source_path=repository_root / "specs/json/policy/policy.json",
        )

        validated: ValidatedPolicyDocument = validator.validate()
        assert isinstance(validated.document, PolicyDocumentCollection)
        collection: PolicyDocumentCollection = validated.document
        assert collection.collection_id == "all_policies"
        assert collection.require_collection(
            collection_id="code_policies"
        ).require_collection(collection_id="python").collection_id == "python"
        assert tuple(
            document.policy_id for document in collection.iter_documents()
        ) == (
            "projectkoios.code.python",
            "projectkoios.code.python-test",
            "projectkoios.code.typescript",
            "projectkoios.code.typescript-test",
            "projectkoios.code.rust",
            "projectkoios.code.rust-test",
            "projectkoios.code.mojo",
            "projectkoios.code.mojo-test",
            "projectkoios.tasks.continuity-and-handoff",
        )

    def test__validate__rejects_duplicate_json_members(
        self,
        tmp_path: Path,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Reject duplicate members through the public validation boundary.

        Parameters
        ----------
        tmp_path
            Isolated pytest directory for the malformed source.
        repository_root
            Canonical active-checkout root supplied by pytest configuration.
        document_family_configuration
            Validated family configuration supplying the policy schema.

        Notes
        -----
        The malformed duplicate member is the independent negative oracle.
        Rejection establishes strict parsing before semantic reconstruction.
        """

        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.POLICY
        )
        schema_source: Path = repository_root / str(family.schema_path)
        schema_target: Path = tmp_path / str(family.schema_path)
        schema_target.parent.mkdir(parents=True)
        schema_target.write_bytes(schema_source.read_bytes())
        source: Path = tmp_path / str(family.source_root) / "duplicate.json"
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text('{"policy_id": "first", "policy_id": "second"}')
        validator: PolicyDocumentValidator = PolicyDocumentValidator(
            repository_root=tmp_path,
            family=family,
            source_path=source,
        )

        with pytest.raises(ValueError, match="duplicate JSON member"):
            validator.validate()
