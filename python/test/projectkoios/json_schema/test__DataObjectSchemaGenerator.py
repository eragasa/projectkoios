"""Class-owned contracts for ``DataObjectSchemaGenerator``.

These routine software-verification tests exercise the bounded public generator
with synthetic immutable DataObjects. They do not establish HTTP publication,
domain semantic validation, or support for annotations outside the contract.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from enum import Enum
from typing import Literal, cast

import jsonschema  # type: ignore[import-untyped]
import pytest
from projectkoios.base import DataObjectModel
from projectkoios.json_schema import (
    JSON_SCHEMA_CONSTRAINTS,
    JSON_SCHEMA_ITEM_CONSTRAINTS,
    DataObjectSchemaGenerationRequest,
    DataObjectSchemaGenerationResult,
    DataObjectSchemaGenerator,
)

type _Revision = Literal["v1"]
type _RecursiveAlias = tuple[_RecursiveAlias, ...]


class _Mode(Enum):
    """Supply a closed string-valued vocabulary for schema testing."""

    PRIMARY = "primary"
    SECONDARY = "secondary"


@dataclass(frozen=True, slots=True)
class _Child(DataObjectModel):
    """Supply one nested DataObjectModel record for schema testing."""

    count: int


@dataclass(frozen=True, slots=True)
class _Envelope(DataObjectModel):
    """Exercise every annotation shape in the bounded generator contract."""

    label: str = field(
        metadata={
            JSON_SCHEMA_CONSTRAINTS: {
                "minLength": 2,
                "maxLength": 12,
            }
        }
    )
    child: _Child
    values: tuple[int, ...] = field(
        metadata={
            JSON_SCHEMA_CONSTRAINTS: {"minItems": 1},
            JSON_SCHEMA_ITEM_CONSTRAINTS: {"minimum": 0},
        }
    )
    pair: tuple[str, bool]
    optional_note: str | None
    mode: _Mode
    tags: list[str]
    revision: _Revision


@dataclass(frozen=True, slots=True)
class _UnsupportedMapping(DataObjectModel):
    """Provide one deliberately unsupported mapping annotation."""

    values: dict[str, str]


@dataclass(frozen=True, slots=True)
class _RecursiveAliasModel(DataObjectModel):
    """Provide one deliberately recursive PEP 695 alias annotation."""

    values: _RecursiveAlias


@dataclass(frozen=True, slots=True)
class _StructuralOverride(DataObjectModel):
    """Provide metadata that attempts to replace annotation-owned shape."""

    value: str = field(metadata={JSON_SCHEMA_CONSTRAINTS: {"type": "integer"}})


class TestDataObjectSchemaGenerator:
    """Own the model-first deterministic JSON Schema generation contract."""

    def test__action__generates_deterministic_supported_schema(self) -> None:
        """Generate one closed schema for all supported annotation families.

        The synthetic dataclasses are the sole shape oracle: exact root
        identity, sorted definitions, primitive types, nested references,
        arrays, fixed tuples, null unions, Enum values, Literal values, and
        metadata constraints are asserted directly. Draft 2020-12 validates a
        representative independent mapping. Passing does not prove support for
        arbitrary serializers, mappings, or domain-level invariants.
        """

        request: DataObjectSchemaGenerationRequest = (
            DataObjectSchemaGenerationRequest(
                model_type=_Envelope,
                schema_id=(
                    "https://projectkoios.com/specs/json/examples/"
                    "envelope/schema/v1/schema.json"
                ),
                schema_version="1.2.3",
                title="Envelope",
                description="Representative generated DataObject schema.",
            )
        )
        generator: DataObjectSchemaGenerator = DataObjectSchemaGenerator()

        first: DataObjectSchemaGenerationResult = generator.action(
            request=request
        )
        second: DataObjectSchemaGenerationResult = generator.action(
            request=request
        )
        schema: dict[str, object] = cast(
            dict[str, object], json.loads(first.schema_bytes)
        )
        definitions: dict[str, object] = cast(
            dict[str, object], schema["$defs"]
        )
        envelope: dict[str, object] = cast(
            dict[str, object], definitions["_Envelope"]
        )
        properties: dict[str, object] = cast(
            dict[str, object], envelope["properties"]
        )
        represented: dict[str, object] = {
            "label": "valid",
            "child": {"count": 2},
            "values": [0, 4],
            "pair": ["enabled", True],
            "optional_note": None,
            "mode": "primary",
            "tags": ["schema", "dataobject"],
            "revision": "v1",
        }

        jsonschema.Draft202012Validator.check_schema(schema)
        jsonschema.Draft202012Validator(schema).validate(represented)
        assert first.schema_bytes == second.schema_bytes
        assert schema["$schema"] == (
            "https://json-schema.org/draft/2020-12/schema"
        )
        assert schema["$id"] == request.schema_id
        assert schema["x-projectkoios-contract-version"] == "1.2.3"
        assert schema["$ref"] == "#/$defs/_Envelope"
        assert list(definitions) == ["_Child", "_Envelope"]
        assert envelope["additionalProperties"] is False
        assert cast(dict[str, object], properties["label"])["minLength"] == 2
        assert cast(dict[str, object], properties["child"])["$ref"] == (
            "#/$defs/_Child"
        )
        assert cast(dict[str, object], properties["mode"])["enum"] == [
            "primary",
            "secondary",
        ]
        assert cast(dict[str, object], properties["revision"])["const"] == (
            "v1"
        )

    def test__schema__rejects_unknown_and_constraint_violations(self) -> None:
        """Reject values outside closed shape and metadata constraints.

        Draft 2020-12 is the independent validation boundary. One extra field
        and one too-short label represent distinct closed-object and field
        constraint failures. Passing does not establish Python reconstruction
        or semantic validation behavior.
        """

        request: DataObjectSchemaGenerationRequest = (
            DataObjectSchemaGenerationRequest(
                model_type=_Envelope,
                schema_id=(
                    "https://projectkoios.com/specs/json/examples/"
                    "envelope/schema/v1/schema.json"
                ),
                schema_version="1.0.0",
                title="Envelope",
            )
        )
        result: DataObjectSchemaGenerationResult = (
            DataObjectSchemaGenerator().action(request=request)
        )
        schema: dict[str, object] = cast(
            dict[str, object], json.loads(result.schema_bytes)
        )
        validator: jsonschema.Draft202012Validator = (
            jsonschema.Draft202012Validator(schema)
        )
        valid: dict[str, object] = {
            "label": "valid",
            "child": {"count": 2},
            "values": [0],
            "pair": ["enabled", True],
            "optional_note": "bounded",
            "mode": "secondary",
            "tags": [],
            "revision": "v1",
        }
        unknown: dict[str, object] = {**valid, "unexpected": True}
        short_label: dict[str, object] = {**valid, "label": "x"}
        boolean_integer: dict[str, object] = {
            **valid,
            "child": {"count": True},
        }

        assert not validator.is_valid(unknown)
        assert not validator.is_valid(short_label)
        assert not validator.is_valid(boolean_integer)

    def test__request__requires_matching_exact_identity_version(self) -> None:
        """Reject a schema identity whose major version does not match.

        The request supplies semantic version 2 while the fixed identity names
        version 1. ValueError is the exact pre-generation acceptance boundary.
        Passing does not establish compatibility meaning within one major
        version or authorize publication of the identity.
        """

        with pytest.raises(
            ValueError,
            match="schema_id major version must match schema_version",
        ):
            DataObjectSchemaGenerationRequest(
                model_type=_Envelope,
                schema_id=(
                    "https://projectkoios.com/specs/json/examples/"
                    "envelope/schema/v1/schema.json"
                ),
                schema_version="2.0.0",
                title="Envelope",
            )
        with pytest.raises(
            ValueError,
            match="schema_version must be canonical semantic",
        ):
            DataObjectSchemaGenerationRequest(
                model_type=_Envelope,
                schema_id=(
                    "https://projectkoios.com/specs/json/examples/"
                    "envelope/schema/v01/schema.json"
                ),
                schema_version="01.0.0",
                title="Envelope",
            )

    def test__result__rejects_noncanonical_or_model_drift_bytes(self) -> None:
        """Reject bytes that do not exactly represent the requested model.

        Invalid JSON and a separately canonical but unrelated Draft 2020-12
        schema exercise distinct result-construction failures. The request and
        model are the independent identity and shape oracle. Passing does not
        validate schemas created outside this generator contract.
        """

        request: DataObjectSchemaGenerationRequest = (
            DataObjectSchemaGenerationRequest(
                model_type=_Envelope,
                schema_id=(
                    "https://projectkoios.com/specs/json/examples/"
                    "envelope/schema/v1/schema.json"
                ),
                schema_version="1.0.0",
                title="Envelope",
            )
        )
        unrelated_schema: dict[str, object] = {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "$id": request.schema_id,
            "title": request.title,
            "type": "object",
            "x-projectkoios-contract-version": request.schema_version,
        }
        unrelated_bytes: bytes = (
            json.dumps(unrelated_schema, indent=2, sort_keys=True) + "\n"
        ).encode("utf-8")

        with pytest.raises(ValueError, match="must contain UTF-8 JSON"):
            DataObjectSchemaGenerationResult(
                request=request,
                schema_bytes=b"x",
            )
        with pytest.raises(
            ValueError,
            match="must match the authoritative DataObject model",
        ):
            DataObjectSchemaGenerationResult(
                request=request,
                schema_bytes=unrelated_bytes,
            )

    def test__action__rejects_unsupported_or_shape_overriding_models(
        self,
    ) -> None:
        """Fail closed for unsupported annotations and structural metadata.

        The contract intentionally excludes mapping annotations and prohibits
        field metadata from replacing annotation-owned structural keywords.
        Exact TypeError and ValueError classes distinguish unsupported model
        shape from prohibited metadata. Passing does not enumerate every
        possible invalid Python annotation.
        """

        unsupported_request: DataObjectSchemaGenerationRequest = (
            DataObjectSchemaGenerationRequest(
                model_type=_UnsupportedMapping,
                schema_id=(
                    "https://projectkoios.com/specs/json/examples/"
                    "unsupported/schema/v1/schema.json"
                ),
                schema_version="1.0.0",
                title="Unsupported",
            )
        )
        recursive_request: DataObjectSchemaGenerationRequest = (
            DataObjectSchemaGenerationRequest(
                model_type=_RecursiveAliasModel,
                schema_id=(
                    "https://projectkoios.com/specs/json/examples/"
                    "recursive-alias/schema/v1/schema.json"
                ),
                schema_version="1.0.0",
                title="Recursive alias",
            )
        )
        override_request: DataObjectSchemaGenerationRequest = (
            DataObjectSchemaGenerationRequest(
                model_type=_StructuralOverride,
                schema_id=(
                    "https://projectkoios.com/specs/json/examples/"
                    "override/schema/v1/schema.json"
                ),
                schema_version="1.0.0",
                title="Override",
            )
        )
        generator: DataObjectSchemaGenerator = DataObjectSchemaGenerator()

        with pytest.raises(
            TypeError, match="unsupported DataObject annotation"
        ):
            generator.action(request=unsupported_request)
        with pytest.raises(
            TypeError,
            match="recursive DataObject aliases are unsupported",
        ):
            generator.action(request=recursive_request)
        with pytest.raises(
            ValueError,
            match="must not override structural key 'type'",
        ):
            generator.action(request=override_request)
