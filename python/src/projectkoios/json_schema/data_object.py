"""Deterministic JSON Schema generation from DataObjectModel dataclasses."""

from __future__ import annotations

import json
import math
import re
import types
from collections.abc import Mapping
from dataclasses import Field, dataclass, fields, is_dataclass
from enum import Enum
from typing import (
    Literal,
    TypeAliasType,
    Union,
    cast,
    get_args,
    get_origin,
    get_type_hints,
)
from urllib.parse import SplitResult, urlsplit

import jsonschema  # type: ignore[import-untyped]
from projectkoios.base import (
    DataObjectActionizer,
    DataObjectActionRequest,
    DataObjectActionResult,
    DataObjectModel,
)

__all__: tuple[str, ...] = (
    "DataObjectSchemaGenerationRequest",
    "DataObjectSchemaGenerationResult",
    "DataObjectSchemaGenerator",
    "JSON_SCHEMA_CONSTRAINTS",
    "JSON_SCHEMA_ITEM_CONSTRAINTS",
)

JSON_SCHEMA_CONSTRAINTS: str = "json_schema"
JSON_SCHEMA_ITEM_CONSTRAINTS: str = "json_schema_items"
_DRAFT_2020_12_ID = "https://json-schema.org/draft/2020-12/schema"
_CONTRACT_VERSION_KEY = "x-projectkoios-contract-version"
_SEMANTIC_VERSION_PATTERN = re.compile(
    r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$"
)
_FORBIDDEN_CONSTRAINT_KEYS = frozenset(
    {
        "$defs",
        "$id",
        "$ref",
        "$schema",
        "additionalProperties",
        "allOf",
        "anyOf",
        "items",
        "oneOf",
        "prefixItems",
        "properties",
        "required",
        "type",
    }
)


@dataclass(frozen=True, slots=True, kw_only=True)
class DataObjectSchemaGenerationRequest(DataObjectActionRequest):
    """Request one exact DataObject JSON Schema artifact.

    Parameters
    ----------
    model_type
        Concrete DataObjectModel dataclass that owns the represented shape.
    schema_id
        Exact canonical HTTPS identity ending in ``/schema.json``.
    schema_version
        Exact semantic contract version represented by the artifact.
    title
        Human-readable schema title.
    description
        Optional human-readable scope statement.
    """

    model_type: type[DataObjectModel]
    schema_id: str
    schema_version: str
    title: str
    description: str | None = None

    def __post_init__(self) -> None:
        """Validate model authority and exact contract identity."""

        if not isinstance(self.model_type, type) or not issubclass(
            self.model_type, DataObjectModel
        ):
            raise TypeError("model_type must be a DataObjectModel type")
        if not is_dataclass(self.model_type):
            raise TypeError("model_type must be a dataclass")
        if type(self.schema_id) is not str:
            raise TypeError("schema_id must be a string")
        identity: SplitResult = urlsplit(self.schema_id)
        if (
            identity.scheme != "https"
            or identity.netloc != "projectkoios.com"
            or not identity.path.startswith("/specs/json/")
            or not identity.path.endswith("/schema.json")
            or identity.query
            or identity.fragment
        ):
            raise ValueError(
                "schema_id must be an exact Project Koios identity"
            )
        if type(self.schema_version) is not str:
            raise TypeError("schema_version must be a string")
        version_match: re.Match[str] | None = (
            _SEMANTIC_VERSION_PATTERN.fullmatch(self.schema_version)
        )
        if version_match is None:
            raise ValueError(
                "schema_version must be canonical semantic major.minor.patch"
            )
        if f"/v{version_match.group(1)}/" not in identity.path:
            raise ValueError(
                "schema_id major version must match schema_version"
            )
        if type(self.title) is not str or not self.title:
            raise TypeError("title must be a nonempty string")
        if self.description is not None and (
            type(self.description) is not str or not self.description
        ):
            raise TypeError("description must be a nonempty string or None")


@dataclass(frozen=True, slots=True, kw_only=True)
class DataObjectSchemaGenerationResult(DataObjectActionResult):
    """Contain canonical generated schema bytes for one exact request."""

    request: DataObjectSchemaGenerationRequest
    schema_bytes: bytes

    def __post_init__(self) -> None:
        """Validate the request, schema identity, and canonical UTF-8 bytes."""

        if not isinstance(self.request, DataObjectSchemaGenerationRequest):
            raise TypeError("request must be DataObjectSchemaGenerationRequest")
        if type(self.schema_bytes) is not bytes or not self.schema_bytes:
            raise TypeError("schema_bytes must be nonempty bytes")
        try:
            decoded: object = json.loads(self.schema_bytes)
        except (UnicodeDecodeError, json.JSONDecodeError) as error:
            raise ValueError("schema_bytes must contain UTF-8 JSON") from error
        if not isinstance(decoded, dict):
            raise ValueError("schema_bytes must contain a JSON object")
        schema: dict[str, object] = cast(dict[str, object], decoded)
        try:
            canonical_bytes: bytes = (
                json.dumps(
                    schema,
                    allow_nan=False,
                    indent=2,
                    sort_keys=True,
                )
                + "\n"
            ).encode("utf-8")
        except (TypeError, ValueError) as error:
            raise ValueError(
                "schema_bytes must contain canonical JSON values"
            ) from error
        if canonical_bytes != self.schema_bytes:
            raise ValueError("schema_bytes must use canonical JSON bytes")
        expected_values: dict[str, object] = {
            "$schema": _DRAFT_2020_12_ID,
            "$id": self.request.schema_id,
            _CONTRACT_VERSION_KEY: self.request.schema_version,
            "title": self.request.title,
        }
        key: str
        expected: object
        for key, expected in expected_values.items():
            if schema.get(key) != expected:
                raise ValueError(
                    f"schema_bytes {key} must match the generation request"
                )
        if self.request.description is None:
            if "description" in schema:
                raise ValueError(
                    "schema_bytes description must match the generation request"
                )
        elif schema.get("description") != self.request.description:
            raise ValueError(
                "schema_bytes description must match the generation request"
            )
        try:
            jsonschema.Draft202012Validator.check_schema(schema)
        except jsonschema.SchemaError as error:
            raise ValueError(
                "schema_bytes must contain a valid Draft 2020-12 schema"
            ) from error
        expected_schema: dict[str, object] = _DataObjectSchemaBuilder().build(
            request=self.request
        )
        expected_schema_bytes: bytes = (
            json.dumps(
                expected_schema,
                allow_nan=False,
                indent=2,
                sort_keys=True,
            )
            + "\n"
        ).encode("utf-8")
        if self.schema_bytes != expected_schema_bytes:
            raise ValueError(
                "schema_bytes must match the authoritative DataObject model"
            )


class DataObjectSchemaGenerator(
    DataObjectActionizer[
        DataObjectSchemaGenerationRequest,
        DataObjectSchemaGenerationResult,
    ]
):
    """Generate deterministic Draft 2020-12 schemas from typed dataclasses."""

    __slots__ = ()

    def action(
        self,
        *,
        request: DataObjectSchemaGenerationRequest,
    ) -> DataObjectSchemaGenerationResult:
        """Return canonical JSON Schema bytes generated from ``request``.

        Parameters
        ----------
        request
            Exact model, identity, version, and annotations to generate.

        Returns
        -------
        DataObjectSchemaGenerationResult
            Immutable canonical UTF-8 schema bytes.
        """

        if not isinstance(request, DataObjectSchemaGenerationRequest):
            raise TypeError("request must be DataObjectSchemaGenerationRequest")
        schema: dict[str, object] = _DataObjectSchemaBuilder().build(
            request=request
        )
        schema_bytes: bytes = (
            json.dumps(
                schema,
                allow_nan=False,
                indent=2,
                sort_keys=True,
            )
            + "\n"
        ).encode("utf-8")
        return DataObjectSchemaGenerationResult(
            request=request,
            schema_bytes=schema_bytes,
        )


class _DataObjectSchemaBuilder:
    """Build one closed schema definition graph from authoritative models."""

    __slots__ = ("_active", "_definition_types", "_definitions")

    def __init__(self) -> None:
        self._active: set[type[DataObjectModel]] = set()
        self._definition_types: dict[str, type[DataObjectModel]] = {}
        self._definitions: dict[str, dict[str, object]] = {}

    def build(
        self,
        *,
        request: DataObjectSchemaGenerationRequest,
    ) -> dict[str, object]:
        """Return the complete root schema for one generation request."""

        root: dict[str, object] = self._schema_for_model(
            model_type=request.model_type
        )
        schema: dict[str, object] = {
            "$schema": _DRAFT_2020_12_ID,
            "$id": request.schema_id,
            _CONTRACT_VERSION_KEY: request.schema_version,
            "title": request.title,
            **root,
            "$defs": {
                name: self._definitions[name]
                for name in sorted(self._definitions)
            },
        }
        if request.description is not None:
            schema["description"] = request.description
        return schema

    def _schema_for_model(
        self,
        *,
        model_type: type[DataObjectModel],
    ) -> dict[str, object]:
        """Return a definition reference for one DataObjectModel dataclass."""

        name: str = model_type.__name__
        existing_type: type[DataObjectModel] | None = (
            self._definition_types.get(name)
        )
        if existing_type is not None and existing_type is not model_type:
            raise TypeError(f"schema definition name collision for {name!r}")
        self._definition_types[name] = model_type
        if name in self._definitions or model_type in self._active:
            return {"$ref": f"#/$defs/{name}"}
        if not is_dataclass(model_type):
            raise TypeError("nested DataObjectModel types must be dataclasses")

        self._active.add(model_type)
        hints: dict[str, object] = get_type_hints(
            model_type,
            include_extras=True,
        )
        properties: dict[str, object] = {}
        required: list[str] = []
        item: Field[object]
        for item in fields(model_type):
            if not item.init:
                continue
            annotation: object | None = hints.get(item.name)
            if annotation is None:
                raise TypeError(
                    f"field {model_type.__name__}.{item.name} lacks a type hint"
                )
            properties[item.name] = self._schema_for_field(
                item=item,
                annotation=annotation,
            )
            required.append(item.name)
        self._active.remove(model_type)
        self._definitions[name] = {
            "type": "object",
            "additionalProperties": False,
            "properties": properties,
            "required": required,
        }
        return {"$ref": f"#/$defs/{name}"}

    def _schema_for_field(
        self,
        *,
        item: Field[object],
        annotation: object,
    ) -> dict[str, object]:
        """Return one annotation schema narrowed by validated metadata."""

        schema: dict[str, object] = self._schema_for_annotation(
            annotation=annotation
        )
        constraints: dict[str, object] | None = self._constraints(
            item=item,
            metadata_key=JSON_SCHEMA_CONSTRAINTS,
        )
        if constraints is not None:
            schema.update(constraints)
        item_constraints: dict[str, object] | None = self._constraints(
            item=item,
            metadata_key=JSON_SCHEMA_ITEM_CONSTRAINTS,
        )
        if item_constraints is None:
            return schema
        array_items: object | None = schema.get("items")
        if not isinstance(array_items, dict):
            raise TypeError(
                f"{JSON_SCHEMA_ITEM_CONSTRAINTS} requires a homogeneous array"
            )
        array_items.update(item_constraints)
        return schema

    def _schema_for_annotation(
        self,
        *,
        annotation: object,
        aliases: frozenset[TypeAliasType] = frozenset(),
    ) -> dict[str, object]:
        """Return the bounded JSON Schema representation of one annotation."""

        if isinstance(annotation, TypeAliasType):
            if annotation in aliases:
                raise TypeError("recursive DataObject aliases are unsupported")
            return self._schema_for_annotation(
                annotation=annotation.__value__,
                aliases=aliases | {annotation},
            )
        origin: object = get_origin(annotation)
        arguments: tuple[object, ...] = get_args(annotation)
        if origin in {types.UnionType, Union}:
            return {
                "anyOf": [
                    self._schema_for_annotation(
                        annotation=argument,
                        aliases=aliases,
                    )
                    for argument in arguments
                ]
            }
        if origin is Literal:
            literal_values: list[object] = [
                self._json_scalar(value=value) for value in arguments
            ]
            if len(literal_values) == 1:
                return {"const": literal_values[0]}
            return {"enum": literal_values}
        if origin is list:
            if len(arguments) != 1:
                raise TypeError("list annotations require one item type")
            return {
                "type": "array",
                "items": self._schema_for_annotation(
                    annotation=arguments[0],
                    aliases=aliases,
                ),
            }
        if origin is tuple:
            if len(arguments) == 2 and arguments[1] is Ellipsis:
                return {
                    "type": "array",
                    "items": self._schema_for_annotation(
                        annotation=arguments[0],
                        aliases=aliases,
                    ),
                }
            return {
                "type": "array",
                "prefixItems": [
                    self._schema_for_annotation(
                        annotation=argument,
                        aliases=aliases,
                    )
                    for argument in arguments
                ],
                "items": False,
                "minItems": len(arguments),
                "maxItems": len(arguments),
            }
        if isinstance(annotation, type) and issubclass(annotation, Enum):
            return {
                "enum": [
                    self._json_scalar(value=member.value)
                    for member in annotation
                ]
            }
        if isinstance(annotation, type) and issubclass(
            annotation, DataObjectModel
        ):
            return self._schema_for_model(model_type=annotation)
        if annotation is type(None):
            return {"type": "null"}
        if annotation is bool:
            return {"type": "boolean"}
        if annotation is int:
            return {"type": "integer"}
        if annotation is float:
            return {"type": "number"}
        if annotation is str:
            return {"type": "string"}
        raise TypeError(f"unsupported DataObject annotation: {annotation!r}")

    def _constraints(
        self,
        *,
        item: Field[object],
        metadata_key: str,
    ) -> dict[str, object] | None:
        """Return one safe JSON constraint mapping from field metadata."""

        value: object | None = item.metadata.get(metadata_key)
        if value is None:
            return None
        if not isinstance(value, Mapping):
            raise TypeError(f"{metadata_key} must be a string-keyed mapping")
        constraints: dict[str, object] = {}
        key: object
        constraint: object
        for key, constraint in value.items():
            if type(key) is not str:
                raise TypeError(
                    f"{metadata_key} must be a string-keyed mapping"
                )
            if key in _FORBIDDEN_CONSTRAINT_KEYS:
                raise ValueError(
                    f"{metadata_key} must not override structural key {key!r}"
                )
            constraints[key] = self._json_value(value=constraint)
        return constraints

    def _json_value(self, *, value: object) -> object:
        """Return one detached exact JSON-compatible metadata value."""

        if value is None or type(value) in {bool, int, str}:
            return value
        if type(value) is float:
            if not math.isfinite(value):
                raise ValueError("JSON Schema metadata numbers must be finite")
            return value
        if isinstance(value, Mapping):
            result: dict[str, object] = {}
            key: object
            member: object
            for key, member in value.items():
                if type(key) is not str:
                    raise TypeError("JSON Schema metadata keys must be strings")
                result[key] = self._json_value(value=member)
            return result
        if isinstance(value, (list, tuple)):
            return [self._json_value(value=member) for member in value]
        raise TypeError(f"unsupported JSON Schema metadata value: {value!r}")

    def _json_scalar(self, *, value: object) -> object:
        """Return one JSON scalar used by Literal or Enum annotations."""

        scalar: object = self._json_value(value=value)
        if isinstance(scalar, (dict, list)):
            raise TypeError("Literal and Enum schema values must be scalars")
        return scalar
