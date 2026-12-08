"""Software contracts for dependency-free typed JSON conversion."""

from __future__ import annotations

from enum import Enum

import pytest
from projectkoios.serialization.typed_values import (
    SerializableValue,
    TypedJsonValueCodec,
)


class UnsupportedEnum(Enum):
    VALUE = "value"


def test__round_trip__nested_values_and_tuples__preserves_types() -> None:
    codec = TypedJsonValueCodec()
    represented: SerializableValue = {
        "enabled": True,
        "labels": ("first", "second"),
        "nested": {"count": 2, "values": [1.5, None]},
    }

    restored = codec.deserialize_bytes(codec.serialize_bytes(represented))

    assert restored == represented
    assert isinstance(restored, dict)
    assert type(restored["labels"]) is tuple


def test__serialize_bytes__mapping_order__is_canonical() -> None:
    codec = TypedJsonValueCodec()

    assert codec.serialize_bytes({"b": 2, "a": 1}) == codec.serialize_bytes(
        {"a": 1, "b": 2}
    )


def test__deserialize_bytes__invalid_json_extensions__rejects() -> None:
    codec = TypedJsonValueCodec()

    with pytest.raises(ValueError, match="duplicate JSON object key"):
        codec.deserialize_bytes(b'{"value": 1, "value": 2}\n')
    with pytest.raises(ValueError, match="nonstandard JSON numeric constant"):
        codec.deserialize_bytes(b'{"value": NaN}\n')


def test__serialize__reserved_tag_and_implicit_enum__rejects() -> None:
    codec = TypedJsonValueCodec()

    with pytest.raises(ValueError, match="reserved"):
        codec.serialize({"__projectkoios_type__": "caller value"})
    with pytest.raises(TypeError, match="unsupported serializable value"):
        codec.serialize(UnsupportedEnum.VALUE)  # type: ignore[arg-type]


def test__deserialize__unknown_tag__rejects() -> None:
    with pytest.raises(ValueError, match="unknown typed JSON tag"):
        TypedJsonValueCodec().deserialize({"__projectkoios_type__": "unknown"})
