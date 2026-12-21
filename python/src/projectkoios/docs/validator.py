"""Strict validation of bounded structured JSON documents."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import cast

import jsonschema  # type: ignore[import-untyped]

MAX_INPUT_BYTES: int = 1_000_000

type JsonObject = dict[str, object]


@dataclass(frozen=True, slots=True)
class ValidatedJsonDocument:
    """Bind one schema-validated JSON object to its exact source bytes.

    Parameters
    ----------
    values
        Validated JSON object without semantic family reconstruction.
    source_bytes
        Exact authoritative bytes used for parsing and validation.
    """

    values: JsonObject
    source_bytes: bytes


class JsonDocumentValidator:
    """Validate one bounded JSON object against a pinned local schema.

    Parameters
    ----------
    schema_path
        Local pinned Draft 2020-12 JSON Schema.
    source_path
        Authoritative JSON object selected for validation.
    """

    __slots__ = ("_schema_path", "_source_path")

    def __init__(self, *, schema_path: Path, source_path: Path) -> None:
        self._schema_path = schema_path
        self._source_path = source_path

    def validate(self) -> ValidatedJsonDocument:
        """Return the schema-validated object and exact source bytes.

        Returns
        -------
        ValidatedJsonDocument
            Correlated parsed object and authoritative input bytes.

        Raises
        ------
        ValueError
            An input is unsafe, malformed, oversized, or not an object.
        jsonschema.ValidationError
            The source does not conform to the pinned schema.
        """

        source_bytes: bytes
        source: JsonObject
        source_bytes, source = self._load_object(path=self._source_path)
        return self._validate_values(source_bytes=source_bytes, source=source)

    def validate_bytes(self, *, source_bytes: bytes) -> ValidatedJsonDocument:
        """Validate bounded candidate bytes without writing a source file."""

        if type(source_bytes) is not bytes or not source_bytes:
            raise TypeError("source_bytes must be nonempty bytes")
        if len(source_bytes) > MAX_INPUT_BYTES:
            raise ValueError(f"input exceeds {MAX_INPUT_BYTES} bytes")
        source = self._decode_object(
            payload=source_bytes,
            label=str(self._source_path),
        )
        return self._validate_values(source_bytes=source_bytes, source=source)

    def _validate_values(
        self,
        *,
        source_bytes: bytes,
        source: JsonObject,
    ) -> ValidatedJsonDocument:
        schema: JsonObject
        _, schema = self._load_object(path=self._schema_path)
        jsonschema.Draft202012Validator.check_schema(schema)
        jsonschema.Draft202012Validator(schema).validate(source)
        return ValidatedJsonDocument(values=source, source_bytes=source_bytes)

    def _reject_duplicate_members(
        self,
        pairs: list[tuple[str, object]],
    ) -> JsonObject:
        """Build one object while rejecting duplicate JSON members.

        Parameters
        ----------
        pairs
            Ordered JSON object members supplied by ``json.loads``.

        Returns
        -------
        JsonObject
            Mapping containing each unique member exactly once.

        Raises
        ------
        ValueError
            A member name occurs more than once.
        """

        result: JsonObject = {}
        for name, value in pairs:
            if name in result:
                raise ValueError(f"duplicate JSON member: {name}")
            result[name] = value
        return result

    def _reject_json_constant(self, value: str) -> object:
        """Reject one non-standard JSON numeric constant.

        Parameters
        ----------
        value
            Non-standard constant supplied by ``json.loads``.

        Returns
        -------
        object
            This method never returns normally.

        Raises
        ------
        ValueError
            Always, because nonfinite JSON constants are prohibited.
        """

        raise ValueError(f"prohibited JSON constant: {value}")

    def _load_object(self, *, path: Path) -> tuple[bytes, JsonObject]:
        """Load one bounded regular JSON object without duplicate members.

        Parameters
        ----------
        path
            Repository input path to load.

        Returns
        -------
        tuple[bytes, JsonObject]
            Exact input bytes and parsed root object.

        Raises
        ------
        ValueError
            The input is unsafe, malformed, oversized, or not an object.
        """

        if path.is_symlink() or not path.is_file():
            raise ValueError(
                f"input must be a regular non-symlinked file: {path}"
            )
        payload: bytes = path.read_bytes()
        if len(payload) > MAX_INPUT_BYTES:
            raise ValueError(f"input exceeds {MAX_INPUT_BYTES} bytes: {path}")
        return payload, self._decode_object(payload=payload, label=str(path))

    def _decode_object(self, *, payload: bytes, label: str) -> JsonObject:
        value: object = json.loads(
            payload,
            object_pairs_hook=self._reject_duplicate_members,
            parse_constant=self._reject_json_constant,
        )
        if type(value) is not dict:
            raise ValueError(f"JSON root must be an object: {label}")
        return cast(JsonObject, value)
