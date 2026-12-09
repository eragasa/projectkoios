"""Contracts for configured deterministic policy-document rendering."""

from __future__ import annotations

from pathlib import Path

from projectkoios.docs.configuration import (
    DocumentFamily,
    DocumentFamilyConfiguration,
    DocumentFamilyName,
)
from projectkoios.policy.docs.renderer import PolicyDocumentRenderer
from projectkoios.policy.docs.validator import PolicyDocumentValidator


class TestPolicyDocumentRenderer:
    """Own configured policy Markdown rendering evidence."""

    def test__validated_rendering__matches_policy_outputs(
        self,
        repository_root: Path,
        document_family_configuration: DocumentFamilyConfiguration,
    ) -> None:
        """Verify every Policy source matches its configured output.

        Parameters
        ----------
        repository_root
            Canonical active-checkout root supplied by pytest configuration.
        document_family_configuration
            Validated family configuration supplying schema and path rules.

        Notes
        -----
        The configured source inventory is the independent oracle. Passing
        establishes byte-current Policy mirrors, not policy acceptance.
        """

        family: DocumentFamily = document_family_configuration.require(
            name=DocumentFamilyName.POLICY
        )
        self._assert_family_outputs(
            repository_root=repository_root,
            family=family,
        )

    def _assert_family_outputs(
        self,
        *,
        repository_root: Path,
        family: DocumentFamily,
    ) -> None:
        """Assert every configured source has its exact Markdown mirror.

        Parameters
        ----------
        repository_root
            Canonical root used to resolve family-relative paths.
        family
            Existing configured Policy family under verification.
        """

        source_paths: tuple[Path, ...] = family.source_paths(
            repository_root=repository_root
        )
        assert source_paths
        for source_path in source_paths:
            validator: PolicyDocumentValidator = PolicyDocumentValidator(
                repository_root=repository_root,
                family=family,
                source_path=source_path,
            )
            renderer: PolicyDocumentRenderer = PolicyDocumentRenderer(
                repository_root=repository_root,
                validator=validator,
            )
            output_path: Path
            rendered: bytes
            output_path, rendered = renderer.validated_rendering()

            assert output_path.read_bytes() == rendered, source_path
            if source_path.name == "policy.json":
                index: str = rendered.decode("utf-8")
                assert "- Collection ID: `all_policies`" in index
                assert "## Code policies" in index
                assert "### Python" in index
                assert "| code | `projectkoios.code.python`" in index
                assert "| test | `projectkoios.code.python-test`" in index
                assert "## Task policies" in index
