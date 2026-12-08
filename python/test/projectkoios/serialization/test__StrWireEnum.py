"""Software contracts for ordinary string-mapped Enum vocabularies."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from enum import Enum
from typing import cast

import pytest
from projectkoios.serialization.enums import StrWireEnum
from projectkoios.serialization.records import BaseTypedRecord
from projectkoios.serialization.typed_values import SerializableValue


class ExampleStrWireEnum(StrWireEnum):
    """Provide a local closed vocabulary for base-class verification."""

    FIRST = "first"
    SECOND = "second"


@dataclass(frozen=True, slots=True)
class ExampleProbeRecord(BaseTypedRecord):
    """Exercise explicit enum conversion in the common record pipeline."""

    probe: ExampleStrWireEnum

    def _mapping(self) -> Mapping[str, SerializableValue]:
        return {"probe": self.probe.to_wire()}

    @classmethod
    def _from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> ExampleProbeRecord:
        if set(values) != {"probe"}:
            raise ValueError("probe-record fields do not match")
        wire = values["probe"]
        if type(wire) is not str:
            raise TypeError("probe must decode to a built-in string")
        return cls(probe=ExampleStrWireEnum.from_wire(wire))


def test__subclass__remains_ordinary_enum_not_string() -> None:
    assert issubclass(ExampleStrWireEnum, Enum)
    assert not issubclass(ExampleStrWireEnum, str)
    assert not isinstance(ExampleStrWireEnum.FIRST, str)


def test__mapping__round_trips_exact_built_in_strings() -> None:
    for member in ExampleStrWireEnum:
        wire = member.to_wire()
        assert type(wire) is str
        assert ExampleStrWireEnum.from_wire(wire) is member


def test__record__uses_explicit_enum_mapping_conversion() -> None:
    record = ExampleProbeRecord(probe=ExampleStrWireEnum.SECOND)

    assert record.to_dict() == {"probe": "second"}
    assert ExampleProbeRecord.from_dict(record.to_dict()) == record
    assert ExampleProbeRecord.from_json(record.to_json()) == record


def test__from_wire__rejects_wrong_or_unknown_strings() -> None:
    with pytest.raises(TypeError, match="built-in string"):
        ExampleStrWireEnum.from_wire(cast(str, True))
    with pytest.raises(ValueError, match="ExampleStrWireEnum"):
        ExampleStrWireEnum.from_wire("unknown")


def test__subclass__rejects_non_string_member_values() -> None:
    with pytest.raises(TypeError, match="member values"):

        class InvalidIntegerWireEnum(StrWireEnum):
            VALUE = 1
