"""Contracts for strict bounded JSON document validation."""

from __future__ import annotations

from pathlib import Path

import jsonschema
import pytest
from projectkoios.docs.validator import (
    MAX_INPUT_BYTES,
    JsonDocumentValidator,
    ValidatedJsonDocument,
)


class TestJsonDocumentValidator:
    """Own safety, schema, and exact-byte validation evidence."""

    def test__validate__retains_exact_valid_source_bytes(
        self,
        tmp_path: Path,
    ) -> None:
        """Return the validated object with its unchanged authoritative bytes.

        Parameters
        ----------
        tmp_path
            Isolated pytest directory for pinned schema and source inputs.

        Notes
        -----
        Equality with the authored byte sequence is the provenance oracle.
        Schema conformance establishes structure without semantic family
        reconstruction.
        """

        schema_path: Path = tmp_path / "schema.json"
        source_path: Path = tmp_path / "source.json"
        schema_path.write_bytes(
            b'{"$schema":"https://json-schema.org/draft/2020-12/schema",'
            b'"type":"object","additionalProperties":false,'
            b'"required":["name"],"properties":{"name":'
            b'{"type":"string"}}}\n'
        )
        source_bytes: bytes = b'{\n  "name": "example"\n}\n'
        source_path.write_bytes(source_bytes)

        validated: ValidatedJsonDocument = JsonDocumentValidator(
            schema_path=schema_path,
            source_path=source_path,
        ).validate()

        assert validated.source_bytes == source_bytes
        assert validated.values == {"name": "example"}

    def test__validate__rejects_unsafe_json_shapes(
        self,
        tmp_path: Path,
    ) -> None:
        """Reject duplicate members, non-objects, and nonfinite constants.

        Parameters
        ----------
        tmp_path
            Isolated pytest directory for pinned schema and source inputs.

        Notes
        -----
        Each authored payload is otherwise independent of semantic document
        fields. Exact failure messages identify the strict JSON boundary.
        """

        schema_path: Path = tmp_path / "schema.json"
        source_path: Path = tmp_path / "source.json"
        schema_path.write_bytes(
            b'{"$schema":"https://json-schema.org/draft/2020-12/schema",'
            b'"type":"object"}\n'
        )
        cases: tuple[tuple[bytes, str], ...] = (
            (b'{"name":"one","name":"two"}', "duplicate JSON member"),
            (b'["not", "an", "object"]', "root must be an object"),
            (b'{"value":NaN}', "prohibited JSON constant"),
        )

        for payload, message in cases:
            source_path.write_bytes(payload)
            with pytest.raises(ValueError, match=message):
                JsonDocumentValidator(
                    schema_path=schema_path,
                    source_path=source_path,
                ).validate()

    def test__validate__rejects_symlinks_and_oversized_inputs(
        self,
        tmp_path: Path,
    ) -> None:
        """Reject unsafe filesystem inputs before parsing.

        Parameters
        ----------
        tmp_path
            Isolated pytest directory for real, linked, and oversized inputs.

        Notes
        -----
        A symlink and a payload one byte beyond the documented maximum are the
        independent safety cases. Their contents need not be valid JSON.
        """

        schema_path: Path = tmp_path / "schema.json"
        target_path: Path = tmp_path / "target.json"
        link_path: Path = tmp_path / "linked.json"
        large_path: Path = tmp_path / "large.json"
        schema_path.write_bytes(b'{"type":"object"}\n')
        target_path.write_bytes(b"{}\n")
        link_path.symlink_to(target_path)
        large_path.write_bytes(b" " * (MAX_INPUT_BYTES + 1))

        with pytest.raises(ValueError, match="non-symlinked"):
            JsonDocumentValidator(
                schema_path=schema_path,
                source_path=link_path,
            ).validate()
        with pytest.raises(ValueError, match="exceeds"):
            JsonDocumentValidator(
                schema_path=schema_path,
                source_path=large_path,
            ).validate()

    def test__validate__rejects_invalid_schema_and_source(
        self,
        tmp_path: Path,
    ) -> None:
        """Reject an invalid pinned schema and a nonconforming source.

        Parameters
        ----------
        tmp_path
            Isolated pytest directory for schema and source failure cases.

        Notes
        -----
        Native jsonschema exceptions are the oracle; the shared validator does
        not relabel or weaken schema failures.
        """

        schema_path: Path = tmp_path / "schema.json"
        source_path: Path = tmp_path / "source.json"
        source_path.write_bytes(b'{"name": 1}\n')
        schema_path.write_bytes(b'{"type":"unknown"}\n')

        with pytest.raises(jsonschema.SchemaError):
            JsonDocumentValidator(
                schema_path=schema_path,
                source_path=source_path,
            ).validate()

        schema_path.write_bytes(
            b'{"type":"object","required":["name"],'
            b'"properties":{"name":{"type":"string"}}}\n'
        )
        with pytest.raises(jsonschema.ValidationError):
            JsonDocumentValidator(
                schema_path=schema_path,
                source_path=source_path,
            ).validate()
