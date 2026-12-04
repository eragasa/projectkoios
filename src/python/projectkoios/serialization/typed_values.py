"""Dependency-free reversible conversion between typed records and JSON."""

from __future__ import annotations

import json
import math
from collections.abc import Mapping
from typing import Protocol, runtime_checkable

type JsonScalar = None | bool | int | float | str
type JsonValue = JsonScalar | list[JsonValue] | dict[str, JsonValue]


@runtime_checkable
class DictionaryRecord(Protocol):
    """Expose one immutable record as a typed mapping."""

    def to_dict(self) -> Mapping[str, SerializableValue]:
        """Return the record mapping before JSON normalization."""
        ...


type SerializableValue = (
    JsonScalar
    | DictionaryRecord
    | list[SerializableValue]
    | tuple[SerializableValue, ...]
    | Mapping[str, SerializableValue]
)

_TAG = "__projectkoios_type__"


class TypedJsonValueCodec:
    """Encode and decode the closed dependency-free Project Koios inventory.

    Domain enums are intentionally not serialized implicitly. Owners project a
    ``StrWireEnum`` with ``to_wire()`` and reconstruct it with ``from_wire()``.
    """

    __slots__ = ()

    def serialize_bytes(self, value: SerializableValue) -> bytes:
        """Serialize one supported value to canonical UTF-8 JSON bytes."""
        represented = self.serialize(value)
        return (
            json.dumps(
                represented,
                allow_nan=False,
                indent=2,
                sort_keys=True,
            )
            + "\n"
        ).encode("utf-8")

    def deserialize_bytes(self, wire: bytes) -> SerializableValue:
        """Deserialize strict UTF-8 JSON bytes to a supported typed value."""
        if type(wire) is not bytes:
            raise TypeError("wire must be built-in bytes")

        def reject_constant(value: str) -> JsonValue:
            raise ValueError(
                f"nonstandard JSON numeric constant is forbidden: {value}"
            )

        def reject_duplicate_keys(
            pairs: list[tuple[str, JsonValue]],
        ) -> dict[str, JsonValue]:
            result: dict[str, JsonValue] = {}
            for key, value in pairs:
                if key in result:
                    raise ValueError(
                        f"duplicate JSON object key is forbidden: {key}"
                    )
                result[key] = value
            return result

        represented: JsonValue = json.loads(
            wire.decode("utf-8"),
            object_pairs_hook=reject_duplicate_keys,
            parse_constant=reject_constant,
        )
        return self.deserialize(represented)

    def serialize(self, value: SerializableValue) -> JsonValue:
        """Normalize one supported typed value to a reversible JSON value."""
        if value is None:
            return None
        if type(value) is bool:
            return value
        if type(value) is int:
            return value
        if type(value) is str:
            return value
        if type(value) is float:
            if not math.isfinite(value):
                raise ValueError("floating values must be finite")
            return value
        if isinstance(value, DictionaryRecord):
            return self.serialize(value.to_dict())
        if isinstance(value, tuple):
            return {
                _TAG: "tuple",
                "items": [self.serialize(item) for item in value],
            }
        if isinstance(value, list):
            return [self.serialize(item) for item in value]
        if isinstance(value, Mapping):
            if not all(type(key) is str for key in value):
                raise TypeError("mapping keys must be built-in strings")
            if _TAG in value:
                raise ValueError(f"mapping key {_TAG!r} is reserved")
            return {key: self.serialize(item) for key, item in value.items()}
        raise TypeError(
            f"unsupported serializable value: {type(value).__qualname__}"
        )

    def deserialize(self, value: JsonValue) -> SerializableValue:
        """Reconstruct one supported typed value from normalized JSON data."""
        if value is None:
            return None
        if type(value) is bool:
            return value
        if type(value) is int:
            return value
        if type(value) is str:
            return value
        if type(value) is float:
            represented_float = value
            if not math.isfinite(represented_float):
                raise ValueError("floating values must be finite")
            return represented_float
        if isinstance(value, list):
            return [self.deserialize(item) for item in value]
        if not isinstance(value, dict):
            raise TypeError("value must belong to the JsonValue inventory")

        tag = value.get(_TAG)
        if tag is None:
            return {key: self.deserialize(item) for key, item in value.items()}
        if type(tag) is not str:
            raise TypeError("typed JSON tags must be built-in strings")
        if tag == "tuple":
            if set(value) != {_TAG, "items"}:
                raise ValueError(
                    "typed JSON object fields do not match its tag"
                )
            items = value["items"]
            if not isinstance(items, list):
                raise TypeError("tuple items must be a JSON array")
            return tuple(self.deserialize(item) for item in items)
        raise ValueError(f"unknown typed JSON tag: {tag}")
