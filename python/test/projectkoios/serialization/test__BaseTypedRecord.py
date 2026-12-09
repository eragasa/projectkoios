"""Class-owned contracts for ``BaseTypedRecord`` post-init validation."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from enum import Enum
from typing import Literal, Self

import pytest
from projectkoios.base import DataObjectModel
from projectkoios.serialization.records import BaseTypedRecord
from projectkoios.serialization.typed_values import SerializableValue


class _MappingRecord(BaseTypedRecord):
    """Supply irrelevant mapping hooks to annotation-validation fixtures."""

    __slots__ = ()

    def _mapping(self) -> Mapping[str, SerializableValue]:
        return {}

    @classmethod
    def from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        raise NotImplementedError


@dataclass(frozen=True, slots=True)
class _NestedModel(DataObjectModel):
    """Represent one nested model accepted by the bounded annotation set."""

    value: str


@dataclass(frozen=True, slots=True)
class _NestedDataclass:
    """Represent one exact non-DataObject dataclass composition."""

    value: str


@dataclass(frozen=True, slots=True)
class _NestedRecord(_MappingRecord):
    """Represent one nested typed record using inherited validation."""

    value: str

    def _mapping(self) -> Mapping[str, SerializableValue]:
        return {"value": self.value}

    @classmethod
    def from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        if set(values) != {"value"}:
            raise ValueError("nested record fields must be exact")
        value: SerializableValue = values["value"]
        if type(value) is not str:
            raise TypeError("nested record value must be a string")
        return cls(value=value)


class _Kind(Enum):
    """Provide one scalar-valued Enum annotation."""

    FIRST = "first"
    SECOND = "second"


type _AliasedUnion = _NestedRecord | _NestedModel
type _NestedAlias = _AliasedUnion | None
type _RecursiveAlias = int | tuple[_RecursiveAlias, ...]


@dataclass(frozen=True, slots=True)
class _SupportedRecord(_MappingRecord):
    """Collect every supported recursive annotation form."""

    enabled: bool
    count: int
    ratio: float
    label: str
    payload: bytes
    optional_count: int | None
    mode: Literal["first", "second"]
    kind: _Kind
    numbers: list[int]
    labels: tuple[str, ...]
    pair: tuple[int, str]
    model: _NestedModel
    dataclass_value: _NestedDataclass
    record: _NestedRecord
    aliased: _AliasedUnion
    nested_alias: _NestedAlias


@dataclass(frozen=True, slots=True)
class _DerivedRecord(_MappingRecord):
    """Set one derived field after initialized fields have been validated."""

    value: str
    identity: str = field(init=False)

    def __post_init__(self) -> None:
        super().__post_init__()
        object.__setattr__(self, "identity", f"record:{self.value}")


@dataclass(frozen=True, slots=True)
class _LegacyRecord(BaseTypedRecord):
    """Retain the deprecated private reconstruction hook for one test."""

    value: str

    def _mapping(self) -> Mapping[str, SerializableValue]:
        return {"value": self.value}

    @classmethod
    def _from_mapping(
        cls,
        values: Mapping[str, SerializableValue],
    ) -> Self:
        value: SerializableValue = values["value"]
        if type(value) is not str:
            raise TypeError("legacy record value must be a string")
        return cls(value=value)


@dataclass(frozen=True, slots=True)
class _UnsupportedRecord(_MappingRecord):
    """Expose one annotation outside the bounded contract."""

    values: dict[str, str]


@dataclass(frozen=True, slots=True)
class _RecursiveAliasRecord(_MappingRecord):
    """Expose one deliberately unsupported recursive alias."""

    value: _RecursiveAlias


class TestBaseTypedRecord:
    """Own software evidence for cooperative annotation validation."""

    @staticmethod
    def _supported_record() -> _SupportedRecord:
        """Return one value spanning the complete supported annotation set."""

        return _SupportedRecord(
            enabled=True,
            count=2,
            ratio=1.5,
            label="record",
            payload=b"payload",
            optional_count=None,
            mode="first",
            kind=_Kind.FIRST,
            numbers=[1, 2],
            labels=("a", "b"),
            pair=(3, "c"),
            model=_NestedModel(value="model"),
            dataclass_value=_NestedDataclass(value="dataclass"),
            record=_NestedRecord(value="nested"),
            aliased=_NestedModel(value="aliased"),
            nested_alias=_NestedRecord(value="nested-alias"),
        )

    def test__post_init__supported_annotations__accepts_exact_values(
        self,
    ) -> None:
        """Accept exact values across the closed annotation inventory.

        The synthetic inherited record spans primitives, byte storage, null
        unions, PEP 695 aliases, Literal, Enum, lists, both tuple forms,
        DataObjectModel, concrete dataclass composition, and nested
        BaseTypedRecord. Exact
        retained values are the independent oracle.
        Passing establishes structural admission only; owner correlations and
        JSON Schema metadata constraints remain outside this test.
        """

        record: _SupportedRecord = self._supported_record()

        assert record.enabled is True
        assert record.numbers == [1, 2]
        assert record.record.value == "nested"

    def test__post_init__wrong_values__rejects_exactly(self) -> None:
        """Reject lookalikes and malformed values at their owning fields.

        Each case corrupts one fresh otherwise-valid frozen record before
        invoking the public cooperative method. The annotation and field name,
        rather than implementation helper output, determine the expected
        TypeError. This covers structural rejection, not domain invariants.
        """

        invalid_values: tuple[tuple[str, object], ...] = (
            ("enabled", 1),
            ("payload", bytearray(b"wrong")),
            ("optional_count", "wrong"),
            ("mode", "unknown"),
            ("kind", "first"),
            ("numbers", [1, "wrong"]),
            ("labels", ["a", "b"]),
            ("pair", (3, 4)),
            ("model", _NestedRecord(value="wrong")),
            ("dataclass_value", _NestedModel(value="wrong")),
            ("record", _NestedModel(value="wrong")),
            ("aliased", _NestedDataclass(value="wrong")),
            ("nested_alias", _NestedDataclass(value="wrong")),
        )
        for field_name, invalid_value in invalid_values:
            record: _SupportedRecord = self._supported_record()
            object.__setattr__(record, field_name, invalid_value)
            with pytest.raises(
                TypeError,
                match=rf"_SupportedRecord\.{field_name}",
            ):
                BaseTypedRecord.__post_init__(record)

    def test__post_init__init_false_field__remains_owner_derived(self) -> None:
        """Leave derived fields to the concrete record lifecycle.

        The fixture invokes the base sieve before assigning its ``init=False``
        identity. Successful construction and the independently expected
        identity prove that only initialized dataclass fields are inspected.
        This does not validate the owner's identity derivation algorithm.
        """

        record = _DerivedRecord(value="value")

        assert record.identity == "record:value"

    def test__from_mapping__public_boundary_preserves_dict_alias(self) -> None:
        """Expose mapping reconstruction without removing dictionary naming.

        One exact synthetic mapping is reconstructed through both public names.
        Equality with an independently constructed record is the oracle.
        Passing establishes API equivalence, not future deprecation policy.
        """

        expected = _NestedRecord(value="nested")

        assert _NestedRecord.from_mapping({"value": "nested"}) == expected
        assert _NestedRecord.from_dict({"value": "nested"}) == expected
        assert _NestedRecord.from_json(expected.to_json()) == expected

    def test__from_mapping__legacy_private_hook__warns(self) -> None:
        """Warn when an unmigrated record uses the private compatibility hook.

        The legacy fixture implements only ``_from_mapping``. Public
        reconstruction must retain compatibility while emitting the declared
        DeprecationWarning. This does not authorize permanent hook retention.
        """

        with pytest.warns(DeprecationWarning, match="_from_mapping"):
            record = _LegacyRecord.from_mapping({"value": "legacy"})

        assert record == _LegacyRecord(value="legacy")

    def test__post_init__unsupported_annotation__fails_closed(self) -> None:
        """Reject an annotation for which no closed sieve stage is defined.

        Dictionary annotations and recursive aliases are deliberately outside
        the bounded inventory. The public cooperative method must therefore
        fail during construction instead of silently skipping the field or
        overflowing recursive compilation. This does not claim that either
        form can never be added through review.
        """

        with pytest.raises(
            TypeError,
            match="unsupported BaseTypedRecord annotation",
        ):
            _UnsupportedRecord(values={"key": "value"})
        with pytest.raises(
            TypeError,
            match="unsupported BaseTypedRecord annotation",
        ):
            _RecursiveAliasRecord(value=1)
