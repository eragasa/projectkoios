"""Artifact-owned contract for the ``projectkoios.json_schema`` package facade.

This routine software-verification test owns the exact intentional exports. It
does not establish schema behavior or compatibility outside these names.
"""

from __future__ import annotations

import projectkoios.json_schema as schema


class TestSchemaPublicApi:
    """Own the exact stable model-first schema-generation export inventory."""

    def test__exports__match_intentional_contract(self) -> None:
        """Expose only requests, results, generator, and metadata keys.

        Exact tuple equality is the package declaration oracle and prevents
        accidental reflective or transitive exports. Passing does not prove the
        behavior of any exported object.
        """

        assert schema.__all__ == (
            "DataObjectSchemaGenerationRequest",
            "DataObjectSchemaGenerationResult",
            "DataObjectSchemaGenerator",
            "JSON_SCHEMA_CONSTRAINTS",
            "JSON_SCHEMA_ITEM_CONSTRAINTS",
        )
